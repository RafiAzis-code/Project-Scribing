import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- KONFIGURASI DASAR ---
video_url = "https://www.youtube.com/watch?v=D-74-10ZPJ4"

# --- SETUP OPSI CHROME ---
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--lang=id")
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
user_agent = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"
chrome_options.add_argument(f"user-agent={user_agent}")

# --- INISIALISASI WEBDRIVER ---
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
driver.get(video_url)

print(f"Mengambil komentar dari: {video_url}")

try:
    # --- Tutup pop-up cookie jika muncul ---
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

    # --- AMBIL KOMENTAR LANGSUNG DARI SELENIUM (BUKAN BeautifulSoup) ---
    comment_elements = driver.find_elements(By.CSS_SELECTOR, "ytd-comment-thread-renderer #content-text")
    list_komentar = [el.text.strip() for el in comment_elements if el.text.strip()]

    print(f"✅ Berhasil mendapatkan {len(list_komentar)} komentar.")

    # --- SIMPAN KE FILE CSV ---
    df = pd.DataFrame(list_komentar, columns=['Komentar'])
    df.to_csv('komentar_youtube_Indonesia_vs_Arab_Saudi.csv', index=False, encoding='utf-8-sig')
    print("Data komentar berhasil disimpan ke file 'komentar_youtube_Indonesia_vs_Arab_Saudi.csv'")

except Exception as e:
    print(f"❌ Terjadi error: {e}")

finally:
    driver.quit()
    print("Browser ditutup.")
