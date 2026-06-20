"""
model.py
Definisi konfigurasi dan arsitektur model TinyGPT.
Diimpor oleh train.py dan inference.py agar tidak ada side-effect.
"""
import torch
import torch.nn as nn
import torch.nn.functional as F
from transformer_blocks import Block, flash_attention_info

# ==========================================
# KONFIGURASI MODEL (satu sumber kebenaran)
# ==========================================
# Disesuaikan untuk corpus berukuran besar (~500 KB / ~70.000+ kata)
SEED          = 42     # Seed untuk reproducibility
VOCAB_SIZE    = 3000   # Vocab jauh lebih besar -> coverage subword luas
BLOCK_SIZE    = 128    # Konteks 128 token: menangkap hubungan antar kalimat
EMBEDDING_DIM = 256    # Representasi lebih kaya per token
N_HEADS       = 8      # 8 attention heads (head_size = 256/8 = 32)
N_LAYERS      = 6      # Jaringan lebih dalam -> abstraksi lebih tinggi
DROPOUT       = 0.15   # Regularisasi tetap kuat untuk menghindari overfitting


class TinyGPT(nn.Module):
    """
    Model Tiny GPT - Decoder-only Transformer.

    Arsitektur (mengikuti GPT-2):
      Token Embedding + Positional Embedding
      -> Dropout
      -> N x Transformer Block (Flash Multi-Head Attention + FFN, Pre-LN)
      -> LayerNorm
      -> Linear Head (proyeksi ke vocab, tied weights)
    """
    def __init__(self):
        super().__init__()
        self.token_embedding    = nn.Embedding(VOCAB_SIZE, EMBEDDING_DIM)
        self.position_embedding = nn.Embedding(BLOCK_SIZE, EMBEDDING_DIM)
        self.drop               = nn.Dropout(DROPOUT)
        self.blocks = nn.Sequential(*[
            Block(EMBEDDING_DIM, BLOCK_SIZE, N_HEADS, DROPOUT)
            for _ in range(N_LAYERS)
        ])
        self.ln_f = nn.LayerNorm(EMBEDDING_DIM)
        self.head = nn.Linear(EMBEDDING_DIM, VOCAB_SIZE, bias=False)

        # Weight tying: bagikan bobot embedding dan head projection
        # Ini adalah teknik yang digunakan di GPT-2 asli untuk mengurangi
        # jumlah parameter dan meningkatkan kualitas generasi.
        self.head.weight = self.token_embedding.weight

        # Inisialisasi bobot - penting untuk stabilitas training awal
        self.apply(self._init_weights)

        # Koreksi khusus untuk projection layers (seperti GPT-2)
        for pn, p in self.named_parameters():
            if pn.endswith("out_proj.weight") or pn.endswith("net.2.weight"):
                nn.init.normal_(p, mean=0.0, std=0.02 / (2 * N_LAYERS) ** 0.5)

    def _init_weights(self, module):
        """Inisialisasi bobot mengikuti paper GPT-2."""
        if isinstance(module, nn.Linear):
            nn.init.normal_(module.weight, mean=0.0, std=0.02)
            if module.bias is not None:
                nn.init.zeros_(module.bias)
        elif isinstance(module, nn.Embedding):
            nn.init.normal_(module.weight, mean=0.0, std=0.02)

    def forward(self, idx: torch.Tensor, targets: torch.Tensor = None):
        device  = idx.device
        B, T    = idx.shape
        assert T <= BLOCK_SIZE, \
            f"Panjang sekuens {T} melebihi BLOCK_SIZE {BLOCK_SIZE}"

        tok_emb = self.token_embedding(idx)                               # (B, T, C)
        pos_emb = self.position_embedding(torch.arange(T, device=device)) # (T, C)
        x       = self.drop(tok_emb + pos_emb)
        x       = self.blocks(x)
        x       = self.ln_f(x)
        logits  = self.head(x)                                             # (B, T, vocab)

        loss = None
        if targets is not None:
            B, T, C = logits.shape
            loss = F.cross_entropy(logits.view(B * T, C), targets.view(B * T))

        return logits, loss

    def count_parameters(self) -> int:
        """Hitung jumlah parameter yang dapat dilatih."""
        return sum(p.numel() for p in self.parameters() if p.requires_grad)


if __name__ == "__main__":
    # Tampilkan info konfigurasi saat dijalankan langsung
    print(flash_attention_info())
    torch.manual_seed(SEED)
    model = TinyGPT()
    print(f"Parameter model : {model.count_parameters():,}")
    print(f"VOCAB_SIZE={VOCAB_SIZE}, BLOCK_SIZE={BLOCK_SIZE}, "
          f"EMBED={EMBEDDING_DIM}, HEADS={N_HEADS}, LAYERS={N_LAYERS}, "
          f"DROPOUT={DROPOUT}")
