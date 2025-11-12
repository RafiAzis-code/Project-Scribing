import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# --- PENGATURAN ---
FILE_INPUT = 'komentar_processed.csv'
FILE_OUTPUT_IMAGE = 'wordcloud_timnas.png'

# --- 1. MEMUAT DATA YANG SUDAH DIPROSES ---
try:
    df = pd.read_csv(FILE_INPUT)
    print(f"Berhasil memuat '{FILE_INPUT}'. Jumlah data: {len(df)}")
    
    if 'processed_text' not in df.columns or df['processed_text'].isnull().all():
        print("Error: Kolom 'processed_text' tidak ditemukan atau semuanya kosong.")
        exit()
        
except FileNotFoundError:
    print(f"Error: File '{FILE_INPUT}' tidak ditemukan. Jalankan skrip preprocessing dulu.")
    exit()
except Exception as e:
    print(f"Error: {e}")
    exit()

# --- 2. MENGGABUNGKAN SEMUA KOMENTAR MENJADI SATU TEKS BESAR ---

df['processed_text'] = df['processed_text'].fillna('') 

text_gabungan = " ".join(komentar for komentar in df['processed_text'])

if not text_gabungan.strip():
    print("Error: Teks gabungan kosong setelah diproses. Tidak ada yang bisa divisualisasikan.")
    exit()
    
print("Berhasil menggabungkan semua teks komentar.")

# --- 3. MEMBUAT DAN MENAMPILKAN WORD CLOUD ---
print("Membuat Word Cloud...")
wordcloud = WordCloud(
    width=1600, 
    height=800, 
    background_color='white', 
    collocations=False
).generate(text_gabungan)

# --- 4. MENAMPILKAN GAMBAR ---
plt.figure(figsize=(10, 5)) 
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis("off") 

# --- 5. MENYIMPAN GAMBAR KE FILE ---
try:
    plt.savefig(FILE_OUTPUT_IMAGE, format='png', dpi=300, bbox_inches='tight')
    print(f"✅ Word Cloud berhasil disimpan ke '{FILE_OUTPUT_IMAGE}'")
except Exception as e:
    print(f"Gagal menyimpan gambar: {e}")

print("Menampilkan Word Cloud...")
plt.show()