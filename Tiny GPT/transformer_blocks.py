"""
transformer_blocks.py
Blok-blok arsitektur Transformer untuk TinyGPT.

Fitur:
  - Flash Attention menggunakan F.scaled_dot_product_attention (PyTorch >= 2.0)
    dengan fallback otomatis ke manual attention jika tidak tersedia.
  - Pre-LayerNorm (lebih stabil dari Post-LayerNorm)
  - GELU activation di Feed-Forward Network
  - Dropout di attention weights dan projection
"""
import torch
import torch.nn as nn
import torch.nn.functional as F

# Deteksi ketersediaan Flash Attention (PyTorch >= 2.0)
_FLASH_AVAILABLE = hasattr(F, "scaled_dot_product_attention")


class MultiHeadAttention(nn.Module):
    """
    Multi-Head Causal Self-Attention.

    Menggunakan Flash Attention (F.scaled_dot_product_attention) jika tersedia
    di PyTorch >= 2.0, karena lebih cepat dan hemat memori (O(N) vs O(N^2)).
    Fallback ke implementasi manual jika tidak tersedia.
    """
    def __init__(self, num_heads: int, embedding_dim: int, block_size: int, dropout: float = 0.1):
        super().__init__()
        assert embedding_dim % num_heads == 0, \
            f"embedding_dim ({embedding_dim}) harus habis dibagi num_heads ({num_heads})"

        self.num_heads   = num_heads
        self.head_size   = embedding_dim // num_heads
        self.dropout_p   = dropout

        # Satu linear untuk Q, K, V sekaligus - lebih efisien
        self.qkv_proj    = nn.Linear(embedding_dim, 3 * embedding_dim, bias=False)
        self.out_proj    = nn.Linear(embedding_dim, embedding_dim, bias=False)
        self.attn_drop   = nn.Dropout(dropout)
        self.proj_drop   = nn.Dropout(dropout)

        # Causal mask untuk fallback manual (hanya dipakai jika Flash tidak ada)
        if not _FLASH_AVAILABLE:
            self.register_buffer(
                "tril",
                torch.tril(torch.ones(block_size, block_size))
            )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, T, C = x.shape

        # Hitung Q, K, V dalam satu langkah
        qkv = self.qkv_proj(x)                              # (B, T, 3*C)
        q, k, v = qkv.split(C, dim=-1)                      # masing-masing (B, T, C)

        # Reshape ke multi-head: (B, nh, T, hs)
        q = q.view(B, T, self.num_heads, self.head_size).transpose(1, 2)
        k = k.view(B, T, self.num_heads, self.head_size).transpose(1, 2)
        v = v.view(B, T, self.num_heads, self.head_size).transpose(1, 2)

        if _FLASH_AVAILABLE:
            # === Flash Attention (PyTorch >= 2.0) ===
            # is_causal=True otomatis menerapkan causal masking
            # dropout_p hanya aktif saat training
            dropout_p = self.dropout_p if self.training else 0.0
            out = F.scaled_dot_product_attention(
                q, k, v,
                attn_mask=None,
                dropout_p=dropout_p,
                is_causal=True
            )
        else:
            # === Manual Attention (Fallback) ===
            scale = self.head_size ** -0.5
            wei   = q @ k.transpose(-2, -1) * scale         # (B, nh, T, T)
            wei   = wei.masked_fill(self.tril[:T, :T] == 0, float("-inf"))
            wei   = F.softmax(wei, dim=-1)
            wei   = self.attn_drop(wei)
            out   = wei @ v                                  # (B, nh, T, hs)

        # Gabungkan heads: (B, nh, T, hs) -> (B, T, C)
        out = out.transpose(1, 2).contiguous().view(B, T, C)
        out = self.proj_drop(self.out_proj(out))
        return out


class FeedForward(nn.Module):
    """
    Position-wise Feed-Forward Network.
    FFN(x) = Linear(GELU(Linear(x)))
    Expand ratio 4x seperti pada GPT-2.
    """
    def __init__(self, embedding_dim: int, dropout: float = 0.1):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(embedding_dim, 4 * embedding_dim),
            nn.GELU(),                        # GELU seperti GPT-2
            nn.Linear(4 * embedding_dim, embedding_dim),
            nn.Dropout(dropout),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)


class Block(nn.Module):
    """
    Satu blok Transformer dengan Pre-LayerNorm:
        x = x + Attention(LN(x))
        x = x + FFN(LN(x))

    Pre-LayerNorm lebih stabil selama training dibandingkan Post-LayerNorm,
    terutama untuk jaringan yang dalam.
    """
    def __init__(self, embedding_dim: int, block_size: int, n_heads: int, dropout: float = 0.1):
        super().__init__()
        self.sa   = MultiHeadAttention(n_heads, embedding_dim, block_size, dropout)
        self.ffwd = FeedForward(embedding_dim, dropout)
        self.ln1  = nn.LayerNorm(embedding_dim)
        self.ln2  = nn.LayerNorm(embedding_dim)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = x + self.sa(self.ln1(x))      # Residual + Attention
        x = x + self.ffwd(self.ln2(x))    # Residual + FFN
        return x


# Informasi Flash Attention tersedia untuk diimpor di luar
def flash_attention_info() -> str:
    if _FLASH_AVAILABLE:
        return "Flash Attention (F.scaled_dot_product_attention) AKTIF"
    return "Flash Attention TIDAK tersedia - menggunakan manual attention (PyTorch < 2.0)"
