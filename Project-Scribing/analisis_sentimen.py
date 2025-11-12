import pandas as pd

# --- PENGATURAN ---
FILE_INPUT = 'komentar_processed.csv'
FILE_LEX_POS = 'positive.txt' 
FILE_LEX_NEG = 'negative.txt' 
FILE_OUTPUT = 'komentar_hasil_sentimen.csv'

# --- 1. MEMUAT KAMUS (LEXICON) ---
print("Memuat kamus sentimen...")
try:
    positive_lexicon = set()
    with open(FILE_LEX_POS, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split('\t')
            if len(parts) >= 1:
                positive_lexicon.add(parts[0])

    negative_lexicon = set()
    with open(FILE_LEX_NEG, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split('\t')
            if len(parts) >= 1:
                negative_lexicon.add(parts[0]) 

    print(f"✅ Berhasil memuat {len(positive_lexicon)} kata positif dan {len(negative_lexicon)} kata negatif.")

except FileNotFoundError:
    print(f"❌ ERROR: File kamus ('{FILE_LEX_POS}' atau '{FILE_LEX_NEG}') tidak ditemukan.")
    exit()
except Exception as e:
    print(f"❌ ERROR saat memuat kamus: {e}")
    exit()

try:
    df = pd.read_csv(FILE_INPUT)
    df['processed_text'] = df['processed_text'].fillna('') 
    print(f"✅ Berhasil memuat '{FILE_INPUT}'.")
except FileNotFoundError:
    print(f"❌ ERROR: File '{FILE_INPUT}' tidak ditemukan. Jalankan skrip preprocessing dulu.")
    exit()

# --- 3. FUNGSI UNTUK SKORING SENTIMEN ---
def hitung_sentimen(teks):
    if not isinstance(teks, str):
        return 'Netral'

    skor = 0
    kata_kata = teks.split() 
    
    for kata in kata_kata:
        if kata in positive_lexicon:
            skor += 1 
        elif kata in negative_lexicon:
            skor -= 1 
            
    # --- 4. KLASIFIKASI HASIL SKOR ---
    if skor > 0:
        return 'Positif'
    elif skor < 0:
        return 'Negatif'
    else:
        return 'Netral' 

# --- 5. TERAPKAN FUNGSI KE SEMUA KOMENTAR ---
print("Memulai analisis sentimen pada semua data...")

df['sentimen'] = df['processed_text'].apply(hitung_sentimen)
print("Analisis sentimen selesai.")

# --- 6. TAMPILKAN RINGKASAN HASIL ---
print("\n--- Ringkasan Hasil Sentimen ---")

hasil_counts = df['sentimen'].value_counts()
print(hasil_counts)

# --- 7. SIMPAN HASIL AKHIR ---
df.to_csv(FILE_OUTPUT, index=False, encoding='utf-8-sig')
print(f"\n✅ Data lengkap dengan label sentimen telah disimpan ke '{FILE_OUTPUT}'")

# Tampilkan contoh hasil
print("\nContoh Hasil Pelabelan:")
print(df[['processed_text', 'sentimen']].head(10))