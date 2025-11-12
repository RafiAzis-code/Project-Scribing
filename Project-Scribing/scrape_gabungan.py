import time
import pandas as pd
import re
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- DAFTAR VIDEO YANG AKAN DI-SCRAPE ---
list_video_scrape = [
    {
        'nama': 'Indonesia vs Arab Saudi',
        'url': 'https://youtu.be/D-74-10ZPJ4?si=aAmyyeRX792Vm-KR'
    },
    {
        'nama': 'Indonesia vs Iraq',
        'url': 'https://www.youtube.com/watch?v=R8flBpvJKr0'
    }
]

def buat_driver():
    """Fungsi untuk setup dan membuat driver Chrome."""
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--lang=id")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    user_agent = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"
    chrome_options.add_argument(f"user-agent={user_agent}")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    return driver

def scrape_komentar(driver, url):
    """Fungsi untuk membuka URL dan men-scrape semua komentar."""
    print(f"\nMengambil komentar dari: {url}")
    driver.get(url)
    
    try:
        try:
            WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label='Setuju']"))
            ).click()
            print("Pop-up cookie ditutup.")
        except:
            pass

        # --- Scroll ke area komentar ---
        print("Menunggu bagian komentar untuk muncul...")
        driver.execute_script("window.scrollTo(0, 600);")
        time.sleep(2)

        WebDriverWait(driver, 30).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "ytd-comments"))
        )
        print("Bagian komentar ditemukan, memulai scrolling...")

        # --- Scroll otomatis sampai berhenti bertambah ---
        last_height = driver.execute_script("return document.documentElement.scrollHeight")
        stagnant_scrolls = 0
        max_stagnant = 3 

        while stagnant_scrolls < max_stagnant:
            driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")
            time.sleep(3)
            new_height = driver.execute_script("return document.documentElement.scrollHeight")
            if new_height == last_height:
                stagnant_scrolls += 1
                print(f"Tidak ada tambahan komentar ({stagnant_scrolls}/{max_stagnant})...")
            else:
                stagnant_scrolls = 0
            last_height = new_height

        print("Selesai scrolling. Mengambil data komentar...")

        # --- Ambil Komentar ---
        comment_elements = driver.find_elements(By.CSS_SELECTOR, "ytd-comment-thread-renderer #content-text")
        list_komentar = [el.text.strip() for el in comment_elements if el.text.strip()]
        
        print(f"✅ Berhasil mendapatkan {len(list_komentar)} komentar.")
        return list_komentar

    except Exception as e:
        print(f"❌ Terjadi error saat scraping {url}: {e}")
        return [] # Kembalikan list kosong jika gagal

# --- PROSES UTAMA ---
if __name__ == "__main__":
    
    driver = buat_driver()
    semua_data_df = [] 

    for video in list_video_scrape:
        komentar_list = scrape_komentar(driver, video['url'])
        
        if komentar_list:
            df = pd.DataFrame(komentar_list, columns=['komentar'])
            df['sumber_video'] = video['nama']
            
            semua_data_df.append(df)
            print(f"Data dari '{video['nama']}' ditambahkan.")


    if semua_data_df:
        df_gabungan = pd.concat(semua_data_df, ignore_index=True)
        
        # --- Simpan ke SATU file CSV ---
        nama_file_output = 'komentar_gabungan.csv'
        df_gabungan.to_csv(nama_file_output, index=False, encoding='utf-8-sig')
        
        print(f"\n--- SEMUA SELESAI ---")
        print(f"Total {len(df_gabungan)} komentar dari {len(semua_data_df)} video.")
        print(f"Data gabungan berhasil disimpan ke '{nama_file_output}'")
    else:
        print("\nTidak ada data yang berhasil di-scrape.")

    driver.quit()
    print("Browser ditutup.")