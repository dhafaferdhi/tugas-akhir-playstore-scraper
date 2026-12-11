# Pengumpulan Ulasan Google Play untuk Tugas Akhir

Bagian pengumpulan data pada program tugas akhir Dhafa Ferdhiansyah.
Skrip Python mengambil ulasan dari Google Play menggunakan
`google-play-scraper`, lalu menyimpannya sebagai CSV dengan pandas.

## Isi repositori

- `scrape_reviews.py` — skrip pengambilan dan ekspor ulasan.
- `requirements.txt` — dependensi Python.

## Menjalankan

Gunakan Python 3 dan buat lingkungan virtual.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scrape_reviews.py
```

Hasil disimpan ke `ulasan_playstore.csv` pada folder tempat perintah dijalankan.
Pengambilan data memerlukan koneksi internet.

## Konfigurasi pada berkas yang dibagikan

| Parameter | Nilai |
| --- | --- |
| ID aplikasi | `com.instagram.android` (Instagram) |
| Bahasa dan negara | Indonesia (`id`) |
| Urutan | Terbaru (`Sort.NEWEST`) |
| Jumlah yang diminta | 100 ulasan |
| Ekspor | CSV, UTF-8 |

Ubah `app_id`, `count`, `lang`, atau `country` di dalam skrip sesuai
kebutuhan pengumpulan data. Jumlah hasil dapat bergantung pada ulasan yang
tersedia dan respons layanan.

## Cakupan

Repositori ini memuat tahap pengumpulan data yang dibagikan pemilik.
Tahap preprocessing, pelatihan model, dan evaluasi analisis sentimen
belum disertakan dalam berkas ini.
