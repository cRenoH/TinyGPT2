"""
train.py
Skrip utama untuk melatih model TinyGPT.

Fitur:
  - Reproducibility  : torch.manual_seed(SEED)
  - Train/Val split  : 90% train, 10% val
  - Optimizer        : AdamW dengan weight_decay=0.01
  - LR Scheduler     : CosineAnnealingLR
  - Gradient Clipping: max_norm=1.0
  - Best model saving: simpan model terbaik berdasarkan val loss
  - Checkpoint resume: lanjutkan training dari checkpoint terakhir dengan flag --resume

Penggunaan:
  python train.py           # Training dari awal
  python train.py --resume  # Lanjutkan dari checkpoint terakhir
"""
import argparse
import os

import matplotlib
matplotlib.use("Agg")   # Backend non-interaktif (tidak perlu display)
import matplotlib.pyplot as plt

import torch
import sentencepiece as spm

from model import TinyGPT, VOCAB_SIZE, BLOCK_SIZE, EMBEDDING_DIM, N_HEADS, N_LAYERS, SEED
from transformer_blocks import flash_attention_info

# ==========================================
# HYPERPARAMETER TRAINING
# ==========================================
LR           = 3e-4     # Learning rate awal
EPOCHS       = 2000     # Maksimum training steps
BATCH_SIZE   = 32       # Batch size
EVAL_EVERY   = 250      # Evaluasi setiap N step
WEIGHT_DECAY = 0.01     # Weight decay konservatif

CHECKPOINT_LAST  = "checkpoint_last.pth"
CHECKPOINT_BEST  = "tinygpt_best.pth"
CHECKPOINT_FINAL = "tinygpt_model.pth"


def get_device():
    """Deteksi perangkat terbaik: CUDA > DirectML (AMD GPU) > CPU."""
    if torch.cuda.is_available():
        return torch.device("cuda")
    try:
        import torch_directml
        return torch_directml.device()
    except ImportError:
        return torch.device("cpu")


DEVICE = get_device()


def print_header():
    device_name = str(DEVICE)
    if 'privateuseone' in device_name.lower():
        device_name = f"DirectML (AMD GPU) [{device_name}]"
    print(f"{'='*55}")
    print(f"  TinyGPT Training")
    print(f"  {flash_attention_info()}")
    print(f"  Device       : {device_name}")
    print(f"  Vocab Size   : {VOCAB_SIZE}")
    print(f"  Block Size   : {BLOCK_SIZE}")
    print(f"  Embed Dim    : {EMBEDDING_DIM}")
    print(f"  Heads/Layers : {N_HEADS} / {N_LAYERS}")
    print(f"  Max Steps    : {EPOCHS}")
    print(f"  Seed         : {SEED}")
    print(f"{'='*55}\n")


def prepare_data():
    """Latih tokenizer BPE dan muat data corpus."""
    print("Melatih Tokenizer SentencePiece (BPE)...")
    spm.SentencePieceTrainer.Train(
        input="corpus.txt",
        model_prefix="tokenizer_bpe",
        vocab_size=VOCAB_SIZE,
        model_type="bpe",
        pad_id=0, unk_id=1, bos_id=2, eos_id=3,
        minloglevel=2
    )

    sp = spm.SentencePieceProcessor()
    sp.load("tokenizer_bpe.model")

    with open("corpus.txt", "r", encoding="utf-8") as f:
        text = f.read()

    ids  = sp.encode(text, out_type=int)
    data = torch.tensor(ids, dtype=torch.long)
    print(f"Total token dalam corpus : {len(data):,}")

    n          = int(0.9 * len(data))
    train_data = data[:n]
    val_data   = data[n:]
    print(f"Train tokens : {len(train_data):,} | Val tokens : {len(val_data):,}\n")

    return train_data, val_data


def get_batch(split: str, train_data, val_data):
    """Ambil mini-batch acak dari split train atau val."""
    source = train_data if split == "train" else val_data
    if len(source) <= BLOCK_SIZE:
        raise ValueError(
            f"Data {split} ({len(source)} token) terlalu kecil untuk block_size {BLOCK_SIZE}."
        )
    ix = torch.randint(len(source) - BLOCK_SIZE, (BATCH_SIZE,))
    x  = torch.stack([source[i:i + BLOCK_SIZE] for i in ix])
    y  = torch.stack([source[i + 1:i + BLOCK_SIZE + 1] for i in ix])
    return x.to(DEVICE), y.to(DEVICE)


@torch.no_grad()
def estimate_loss(model, train_data, val_data, eval_iters: int = 20) -> dict:
    """Estimasi rata-rata loss pada train dan val split."""
    out = {}
    model.eval()
    for split in ["train", "val"]:
        losses = torch.zeros(eval_iters)
        for k in range(eval_iters):
            X, Y = get_batch(split, train_data, val_data)
            _, loss = model(X, Y)
            losses[k] = loss.item()
        out[split] = losses.mean().item()
    model.train()
    return out


def save_checkpoint(model, optimizer, scheduler, step, best_val_loss, path):
    """Simpan checkpoint lengkap untuk resume."""
    torch.save({
        "step":          step,
        "model":         model.state_dict(),
        "optimizer":     optimizer.state_dict(),
        "scheduler":     scheduler.state_dict(),
        "best_val_loss": best_val_loss,
    }, path)


def load_checkpoint(model, optimizer, scheduler, path):
    """Muat checkpoint dan kembalikan step dan best_val_loss."""
    ckpt = torch.load(path, weights_only=False, map_location=DEVICE)
    model.load_state_dict(ckpt["model"])
    optimizer.load_state_dict(ckpt["optimizer"])
    scheduler.load_state_dict(ckpt["scheduler"])
    print(f"Checkpoint dimuat dari '{path}' (step={ckpt['step']:,}, "
          f"best_val={ckpt['best_val_loss']:.4f})\n")
    return ckpt["step"], ckpt["best_val_loss"]


def plot_loss_curve(train_losses, val_losses, eval_steps, output_path="loss_curve.png"):
    """Simpan plot kurva loss ke file PNG."""
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(eval_steps, train_losses, "b-o", markersize=4, label="Train Loss")
    ax.plot(eval_steps, val_losses,   "r--s", markersize=4, label="Val Loss")
    ax.set_title("TinyGPT - Loss Curve", fontsize=14)
    ax.set_xlabel("Training Step")
    ax.set_ylabel("Cross-Entropy Loss")
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close(fig)
    print(f"Loss curve disimpan ke '{output_path}'")


# ==========================================
# MAIN
# ==========================================
def main():
    parser = argparse.ArgumentParser(description="Training TinyGPT")
    parser.add_argument("--resume", action="store_true",
                        help="Lanjutkan training dari checkpoint terakhir")
    args = parser.parse_args()

    print_header()

    # Reproducibility
    torch.manual_seed(SEED)
    if torch.cuda.is_available():
        torch.cuda.manual_seed(SEED)

    # Data
    train_data, val_data = prepare_data()

    # Model & Optimizer
    model     = TinyGPT().to(DEVICE)
    n_params  = model.count_parameters()
    print(f"Parameter model : {n_params:,}\n")

    optimizer = torch.optim.AdamW(model.parameters(), lr=LR, weight_decay=WEIGHT_DECAY)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(
        optimizer, T_max=EPOCHS, eta_min=1e-5
    )

    # Resume dari checkpoint jika diminta
    start_step    = 0
    best_val_loss = float("inf")
    if args.resume and os.path.exists(CHECKPOINT_LAST):
        start_step, best_val_loss = load_checkpoint(model, optimizer, scheduler, CHECKPOINT_LAST)
        # Jika sudah melewati EPOCHS, langsung selesai
        if start_step >= EPOCHS:
            print(f"Training sudah selesai (step {start_step} >= EPOCHS {EPOCHS}).")
            print(f"Gunakan model terbaik: '{CHECKPOINT_BEST}'\n")
            return
    elif args.resume:
        print(f"Warning: --resume diberikan tapi '{CHECKPOINT_LAST}' tidak ditemukan. "
              "Memulai dari awal.\n")

    # Riwayat loss untuk plotting
    train_losses_hist = []
    val_losses_hist   = []
    eval_steps_hist   = []

    # ==========================================
    # TRAINING LOOP
    # ==========================================
    print("Memulai training...\n")
    print(f"{'Step':>6} | {'Train Loss':>10} | {'Val Loss':>10} | {'LR':>10} | Status")
    print("-" * 60)

    for step in range(start_step, EPOCHS):
        # Forward + backward
        xb, yb       = get_batch("train", train_data, val_data)
        logits, loss = model(xb, yb)

        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
        optimizer.step()
        scheduler.step()

        # Evaluasi berkala
        if step % EVAL_EVERY == 0 or step == EPOCHS - 1:
            losses     = estimate_loss(model, train_data, val_data)
            current_lr = scheduler.get_last_lr()[0]

            train_losses_hist.append(losses["train"])
            val_losses_hist.append(losses["val"])
            eval_steps_hist.append(step)

            # Simpan model terbaik
            if losses["val"] < best_val_loss:
                best_val_loss = losses["val"]
                torch.save(model.state_dict(), CHECKPOINT_BEST)
                status = "* BEST"
            else:
                status = ""

            print(f"{step:>6} | {losses['train']:>10.4f} | {losses['val']:>10.4f} | "
                  f"{current_lr:>10.6f} | {status}")

            # Simpan checkpoint untuk resume
            save_checkpoint(model, optimizer, scheduler, step, best_val_loss, CHECKPOINT_LAST)

    # Simpan model final
    torch.save(model.state_dict(), CHECKPOINT_FINAL)
    print(f"\nTraining selesai!")
    print(f"  Model final   disimpan: '{CHECKPOINT_FINAL}'")
    print(f"  Model terbaik disimpan: '{CHECKPOINT_BEST}' (val loss: {best_val_loss:.4f})")

    # Plot kurva loss
    plot_loss_curve(train_losses_hist, val_losses_hist, eval_steps_hist)


if __name__ == "__main__":
    main()
