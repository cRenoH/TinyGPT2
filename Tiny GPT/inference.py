"""
inference.py
Skrip untuk menguji model TinyGPT yang sudah dilatih.

Fitur:
  - Temperature sampling  (kontrol tingkat kreativitas teks)
  - Top-K sampling        (batasi pilihan ke K token terbaik)
  - Top-P / Nucleus sampling (batasi pilihan ke token yang total prob-nya >= P)
  - Bisa memilih antara model 'final' atau 'best' checkpoint
  - Top-K dan Top-P bisa digunakan secara terpisah maupun dikombinasikan

Penggunaan:
  python inference.py
"""
import os
import torch
import torch.nn.functional as F
import sentencepiece as spm

from model import TinyGPT, BLOCK_SIZE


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


@torch.no_grad()
def generate(
    model,
    sp,
    prompt: str,
    max_new_tokens: int = 100,
    temperature: float = 0.8,
    top_k: int = 40,
    top_p: float = 0.9,
) -> str:
    """
    Generate teks dari sebuah prompt menggunakan temperature + top-k + top-p sampling.

    Args:
        model         : model TinyGPT yang sudah dilatih.
        sp            : SentencePieceProcessor yang dimuat.
        prompt        : kalimat awal (seed) untuk generasi.
        max_new_tokens: jumlah token baru yang akan dihasilkan.
        temperature   : nilai antara 0.5 - 1.5.
                        Rendah (0.5) = lebih koheren & repetitif.
                        Tinggi (1.2) = lebih kreatif & beragam.
        top_k         : ambil K token dengan probabilitas tertinggi.
                        0 = nonaktifkan Top-K filtering.
        top_p         : Nucleus sampling - pertahankan token terkecil yang
                        total probabilitasnya >= top_p.
                        1.0 = nonaktifkan Top-P filtering.

    Returns:
        String teks yang dihasilkan (termasuk prompt).
    """
    model.eval()

    context_ids = sp.encode_as_ids(prompt)
    idx         = torch.tensor([context_ids], dtype=torch.long, device=DEVICE)

    print(f"\n{'='*55}")
    print(f"  PROMPT   : {prompt}")
    print(f"  Panjang  : {max_new_tokens} token baru")
    print(f"  Temp     : {temperature} | Top-K : {top_k} | Top-P : {top_p}")
    print(f"{'='*55}")

    for _ in range(max_new_tokens):
        # Potong konteks agar tidak melebihi BLOCK_SIZE
        idx_cond = idx[:, -BLOCK_SIZE:]

        logits, _ = model(idx_cond)
        logits    = logits[:, -1, :]   # Prediksi token terakhir: (B, vocab)

        # === Temperature Scaling ===
        logits = logits / temperature

        # === Top-K Filtering ===
        if top_k > 0:
            # Pertahankan hanya top_k logit terbesar; sisanya -inf
            values, _ = torch.topk(logits, min(top_k, logits.size(-1)))
            min_val   = values[:, -1].unsqueeze(-1)
            logits    = logits.masked_fill(logits < min_val, float("-inf"))

        # === Top-P / Nucleus Sampling ===
        if top_p < 1.0:
            # Urutkan logit dari besar ke kecil
            sorted_logits, sorted_indices = torch.sort(logits, descending=True)
            cumulative_probs = torch.cumsum(F.softmax(sorted_logits, dim=-1), dim=-1)

            # Hapus token yang berada di atas ambang batas kumulatif top_p
            # (geser ke kanan satu posisi agar kita menyertakan token yang melewati ambang)
            sorted_indices_to_remove = cumulative_probs - F.softmax(sorted_logits, dim=-1) > top_p
            sorted_logits[sorted_indices_to_remove] = float("-inf")

            # Kembalikan ke urutan asli
            logits = logits.scatter(1, sorted_indices, sorted_logits)

        probs    = F.softmax(logits, dim=-1)
        next_idx = torch.multinomial(probs, num_samples=1)
        idx      = torch.cat((idx, next_idx), dim=1)

    generated_ids  = idx[0].tolist()
    generated_text = sp.decode(generated_ids)

    print("\n--- HASIL GENERASI ---")
    print(generated_text)
    print("----------------------\n")
    return generated_text


if __name__ == "__main__":
    # ==========================================
    # Muat Tokenizer
    # ==========================================
    tokenizer_path = "tokenizer_bpe.model"
    if not os.path.exists(tokenizer_path):
        print(f"Error: '{tokenizer_path}' tidak ditemukan.")
        print("Jalankan 'python train.py' terlebih dahulu.")
        exit(1)

    sp = spm.SentencePieceProcessor()
    sp.load(tokenizer_path)

    # ==========================================
    # Muat Model
    # ==========================================
    model = TinyGPT().to(DEVICE)
    if os.path.exists("tinygpt_best.pth"):
        model.load_state_dict(torch.load("tinygpt_best.pth", weights_only=True, map_location=DEVICE))
        print("Memuat model TERBAIK (tinygpt_best.pth)...")
    elif os.path.exists("tinygpt_model.pth"):
        model.load_state_dict(torch.load("tinygpt_model.pth", weights_only=True, map_location=DEVICE))
        print("Memuat model FINAL (tinygpt_model.pth)...")
    else:
        print("Error: Tidak ada file model yang ditemukan.")
        print("Jalankan 'python train.py' terlebih dahulu.")
        exit(1)

    # ==========================================
    # Eksperimen Teks Generasi
    # ==========================================

    # Percobaan 1: Teks koheren - temperature rendah, top-k ketat
    generate(model, sp,
             prompt="Alan Turing menemukan",
             max_new_tokens=80,
             temperature=0.7,
             top_k=30,
             top_p=0.9)

    # Percobaan 2: Nucleus sampling murni - nonaktifkan top-k, andalkan top-p
    generate(model, sp,
             prompt="Nikola Tesla",
             max_new_tokens=80,
             temperature=0.9,
             top_k=0,         # Top-K dinonaktifkan
             top_p=0.92)

    # Percobaan 3: Kombinasi top-k dan top-p (pendekatan GPT standar)
    generate(model, sp,
             prompt="Penemuan transistor",
             max_new_tokens=60,
             temperature=0.8,
             top_k=50,
             top_p=0.95)

    # Percobaan 4: Teks kreatif - temperature tinggi
    generate(model, sp,
             prompt="Jaringan saraf tiruan",
             max_new_tokens=80,
             temperature=1.1,
             top_k=50,
             top_p=0.95)

    # Percobaan 5: Greedy-like - temperature sangat rendah
    generate(model, sp,
             prompt="Komputer pertama di dunia",
             max_new_tokens=60,
             temperature=0.5,
             top_k=20,
             top_p=0.85)
