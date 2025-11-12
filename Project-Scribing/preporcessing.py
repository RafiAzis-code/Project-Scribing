import pandas as pd
import re
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory

# --- PENGATURAN ---
FILE_INPUT = 'komentar_bersih_final.csv'
FILE_OUTPUT = 'komentar_processed.csv'

# --- 1. MEMUAT DATA BERSIH ---
try:
    df = pd.read_csv(FILE_INPUT)
    print(f"Berhasil memuat '{FILE_INPUT}'. Jumlah data: {len(df)}")
    if 'komentar_bersih' not in df.columns:
        print("Error: Kolom 'komentar_bersih' tidak ditemukan.")
        exit()
except FileNotFoundError:
    print(f"Error: File '{FILE_INPUT}' tidak ditemukan. Jalankan skrip cleaning dulu.")
    exit()

# --- 2. CASE FOLDING ---
print("Memulai 1: Case Folding (lowercase)...")
df['processed_text'] = df['komentar_bersih'].str.lower()
print("Case Folding selesai.")


# --- 3. STOPWORD REMOVAL ---
print("Memulai 2: Stopword Removal...")
factory = StopWordRemoverFactory()
stopword = factory.create_stop_word_remover()

def remove_stopwords(teks):
    if not isinstance(teks, str):
        return ""
    return stopword.remove(teks)


df['processed_text'] = df['processed_text'].apply(remove_stopwords)
print("Stopword Removal selesai.")


# --- 4. STEMMING ---
print("Memulai 3: Stemming...")
factory_stem = StemmerFactory()
stemmer = factory_stem.create_stemmer()

# Buat fungsi untuk stemming
def stem_text(teks):
    if not isinstance(teks, str):
        return ""
    return stemmer.stem(teks)


df['processed_text'] = df['processed_text'].apply(stem_text)
print("Stemming selesai.")


# --- 5. HAPUS BARIS KOSONG ---
df_final = df[df['processed_text'] != '']
df_final = df_final.dropna(subset=['processed_text'])

# --- 6. SIMPAN HASIL AKHIR ---
print("\n--- 🤖 PROSES SELESAI ---")
print(f"Jumlah data setelah preprocessing: {len(df_final)}")
df_final.to_csv(FILE_OUTPUT, index=False, encoding='utf-8-sig')
print(f"Data yang sudah diproses disimpan ke '{FILE_OUTPUT}'")

# Tampilkan perbandingan
print("\nContoh Hasil Preprocessing:")
print(df_final[['komentar_bersih', 'processed_text']].head(10))