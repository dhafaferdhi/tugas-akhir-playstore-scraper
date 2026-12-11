from google_play_scraper import reviews, Sort
import pandas as pd

# Ganti dengan ID aplikasi yang ingin Anda scrape
app_id = "com.instagram.android"

# Mengambil ulasan aplikasi
result, _ = reviews(
    app_id,
    lang="id",  # Bahasa Indonesia
    country="id",  # Negara Indonesia
    sort=Sort.NEWEST,  # Ulasan terbaru
    count=100  # Jumlah ulasan yang ingin diambil
)

# Konversi hasil ke DataFrame
df = pd.DataFrame(result)

# Simpan ke file CSV
df.to_csv("ulasan_playstore.csv", index=False, encoding="utf-8")

print("Scraping selesai! Data disimpan dalam ulasan_playstore.csv")
