import pandas as pd
import re

NAMA_FILE_INPUT = 'komentar_gabungan.csv'
NAMA_FILE_OUTPUT = 'komentar_bersih_final.csv'
NAMA_KOLOM = 'komentar'

# --- 1. MEMUAT DATA GABUNGAN ---
print(f"Memuat data dari '{NAMA_FILE_INPUT}'...")
try:
    df = pd.read_csv(NAMA_FILE_INPUT)
    print(f"Berhasil memuat. Jumlah data awal: {len(df)} baris.")
    
    if NAMA_KOLOM not in df.columns:
        print(f"Error: Kolom '{NAMA_KOLOM}' tidak ditemukan.")
        exit()
        
    print(df.head())
    
except FileNotFoundError:
    print(f"Error: File '{NAMA_FILE_INPUT}' tidak ditemukan. Jalankan skrip scraping dulu.")
    exit()

# --- 2. HAPUS DUPLIKAT ---
print(f"\nJumlah data sebelum hapus duplikat: {len(df)}")
df_bersih = df.drop_duplicates(subset=[NAMA_KOLOM], keep='first')
print(f"Jumlah data setelah hapus duplikat: {len(df_bersih)}")

# --- 3. HAPUS SPAM (FILTER DASAR) ---

df_bersih = df_bersih[~df_bersih[NAMA_KOLOM].str.contains('http|www\.', case=False, na=False)]
print(f"Jumlah data setelah filter link: {len(df_bersih)}")

# Hapus komentar yang mengandung kata kunci spam (sesuaikan)
kata_spam = ['promo', 'slot', 'judi online', 'daftar di', 'wa.me', 'bitcoin']
pola_spam = '|'.join(kata_spam)
df_bersih = df_bersih[~df_bersih[NAMA_KOLOM].str.contains(pola_spam, case=False, na=False)]
print(f"Jumlah data setelah filter kata spam: {len(df_bersih)}")

# --- 4. BERSIHKAN TEKS TIDAK RELEVAN (Emoji, Mention, Tanda Baca) ---
def bersihkan_teks(teks):
    if not isinstance(teks, str):
        return ""

    teks = re.sub(r'@[A-Za-z0-9_]+', '', teks)
    teks = re.sub(r'https?://\S+', '', teks) 
    
    # Hapus emoji
    emoji_pattern = re.compile(
        "["
        "\U0001F600-\U0001F64F"  # emoticons
        "\U0001F300-\U0001F5FF"  # symbols & pictographs
        "\U0001F680-\U0001F6FF"  # transport & map symbols
        "\U0001F1E0-\U0001F1FF"  # flags (iOS)
        "\U00002702-\U000027B0"
        "\U000024C2-\U0001F251"
        "]+",
        flags=re.UNICODE,
    )
    teks = emoji_pattern.sub(r'', teks)
    
    teks = re.sub(r'[^A-Za-z0-9\s]', '', teks) 
    teks = re.sub(r'\s+', ' ', teks).strip() 
    
    return teks

print("\nMembersihkan teks (hapus emoji, tanda baca, dll)...")

df_bersih['komentar_bersih'] = df_bersih[NAMA_KOLOM].apply(bersihkan_teks)

# --- 5. TANGANI NILAI KOSONG ---
df_final = df_bersih[df_bersih['komentar_bersih'] != '']
df_final = df_final.dropna(subset=['komentar_bersih'])

print(f"\n--- 🧹 SELESAI PEMBERSIHAN ---")
print(f"Jumlah data awal: {len(df)}")
print(f"Jumlah data akhir (bersih): {len(df_final)}")

# --- 6. SIMPAN HASIL AKHIR ---
df_final.to_csv(NAMA_FILE_OUTPUT, index=False, encoding='utf-8-sig')
print(f"Data bersih telah disimpan ke '{NAMA_FILE_OUTPUT}'")
print("\nSekarang Anda siap untuk tahap Preprocessing Teks (case folding, stopword, stemming).")