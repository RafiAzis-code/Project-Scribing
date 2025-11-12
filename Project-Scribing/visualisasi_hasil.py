import pandas as pd
import matplotlib.pyplot as plt

# --- PENGATURAN ---
FILE_INPUT = 'komentar_hasil_sentimen.csv'
FILE_OUTPUT_BAR = 'grafik_sentimen_batang.png'
FILE_OUTPUT_PIE = 'grafik_sentimen_pie.png'

# --- 1. MEMUAT DATA HASIL SENTIMEN ---
print(f"Memuat data dari '{FILE_INPUT}'...")
try:
    df = pd.read_csv(FILE_INPUT)
    if 'sentimen' not in df.columns:
        print("Error: Kolom 'sentimen' tidak ditemukan.")
        exit()
except FileNotFoundError:
    print(f"Error: File '{FILE_INPUT}' tidak ditemukan. Jalankan skrip analisis sentimen dulu.")
    exit()

# --- 2. MENGHITUNG JUMLAH TIAP KATEGORI ---
sentiment_counts = df['sentimen'].value_counts()
print("Hasil Perhitungan Sentimen:")
print(sentiment_counts)

# --- 3. MEMBUAT GRAFIK BATANG (BAR CHART) ---
print(f"Membuat Grafik Batang... -> {FILE_OUTPUT_BAR}")

colors_bar = {'Positif': 'green', 'Negatif': 'red', 'Netral': 'grey'}
bar_colors = [colors_bar.get(s, 'blue') for s in sentiment_counts.index]

plt.figure(figsize=(8, 6))
bars = plt.bar(sentiment_counts.index, sentiment_counts.values, color=bar_colors)

for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2.0, yval, int(yval), va='bottom', ha='center')

plt.title('Distribusi Sentimen Komentar Timnas')
plt.xlabel('Sentimen')
plt.ylabel('Jumlah Komentar')
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Simpan gambar
plt.savefig(FILE_OUTPUT_BAR, dpi=300)

# --- 4. MEMBUAT DIAGRAM LINGKARAN (PIE CHART) ---
print(f"Membuat Diagram Lingkaran... -> {FILE_OUTPUT_PIE}")

colors_pie = [colors_bar.get(s, 'blue') for s in sentiment_counts.index]

plt.figure(figsize=(8, 8))
plt.pie(
    sentiment_counts.values, 
    labels=sentiment_counts.index, 
    colors=colors_pie,
    autopct='%1.1f%%', 
    startangle=90,      
    pctdistance=0.85    
)

centre_circle = plt.Circle((0,0),0.70,fc='white')
fig = plt.gcf()
fig.gca().add_artist(centre_circle)

plt.title('Proporsi Sentimen Komentar Timnas')
plt.legend(sentiment_counts.index, loc="best")
plt.axis('equal') 

# Simpan gambar
plt.savefig(FILE_OUTPUT_PIE, dpi=300)

print(f"\n✅ Visualisasi berhasil disimpan!")
print(f"-> {FILE_OUTPUT_BAR}")
print(f"-> {FILE_OUTPUT_PIE}")

plt.show()