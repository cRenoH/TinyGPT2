import sentencepiece as spm
import os

# Fungsi utilitas untuk train dan test tokenizer
def train_and_test_tokenizer(input_file, model_type, vocab_size, test_sentence):
    model_prefix = f"tokenizer_{model_type}_{vocab_size}"
    
    # Train Tokenizer
    print(f"\n--- Melatih {model_type.upper()} dengan Vocab Size {vocab_size} ---")
    spm.SentencePieceTrainer.Train(
        input=input_file,
        model_prefix=model_prefix,
        vocab_size=vocab_size,     
        model_type=model_type,
        pad_id=0, unk_id=1, bos_id=2, eos_id=3
    )
    
    # Load model yang sudah dilatih
    sp = spm.SentencePieceProcessor()
    sp.load(f"{model_prefix}.model")
    
    # Melakukan Tokenisasi pada kalimat uji
    encoded_ids = sp.encode_as_ids(test_sentence)
    encoded_pieces = sp.encode_as_pieces(test_sentence)
    
    print(f"Kalimat asli    : '{test_sentence}'")
    print(f"Hasil Token (ID): {encoded_ids}")
    print(f"Hasil Potongan  : {encoded_pieces}")
    print(f"Jumlah Token    : {len(encoded_pieces)}")
    return encoded_pieces

def run_experiment():
    input_text_file = "corpus.txt"
    test_sentence = "Alan Turing adalah pahlawan kriptografi komputer mekanik."
    
    print("=== EKSPERIMEN TOKENISASI SENTENCEPIECE ===")
    
    # Eksperimen 1: BPE (Byte-Pair Encoding) vs Unigram pada Vocab Kecil (100)
    train_and_test_tokenizer(input_text_file, "bpe", 100, test_sentence)
    train_and_test_tokenizer(input_text_file, "unigram", 100, test_sentence)

    # Eksperimen 2: BPE vs Unigram pada Vocab Besar (500)
    train_and_test_tokenizer(input_text_file, "bpe", 500, test_sentence)
    train_and_test_tokenizer(input_text_file, "unigram", 500, test_sentence)

if __name__ == "__main__":
    if not os.path.exists("corpus.txt"):
        print("Error: corpus.txt tidak ditemukan.")
    else:
        run_experiment()
