# Analisis Sentimen Access by KAI — Tugas Akhir

Penelitian Dhafa Ferdhiansyah (Informatika, Institut Teknologi Nasional Bandung, 2026).

**Judul penelitian:** Penerapan InSet Lexicon terhadap Kinerja Fine-Tuning IndoBERT
pada Ulasan Pengguna Aplikasi Access by KAI.

## Ringkasan penelitian

Penelitian menggunakan 6.180 ulasan Access by KAI dari Google Play Store setelah
scraping dan preprocessing. Sentimen diklasifikasikan menjadi positif, netral,
dan negatif. Pembagian data adalah 80:20, dengan 1.236 ulasan untuk pengujian.

Dua skenario fine-tuning IndoBERT dibandingkan berdasarkan sumber labelnya.
Baseline menggunakan label dari rating, sedangkan skenario kedua menggunakan
label dari InSet Lexicon.

| Metrik | Baseline (rating) | InSet Lexicon |
| --- | --- | --- |
| Akurasi | 83,25% | 92,88% |
| Precision weighted | 80,30% | 92,91% |
| Recall weighted | 83,25% | 92,88% |
| F1-score weighted | 80,67% | 92,82% |

Selisih F1-score yang dilaporkan adalah **12,15 poin persentase**.
Sumber label dan distribusi kelas kedua skenario berbeda. Buku TA menjelaskan
bahwa skor skenario InSet juga mencerminkan konsistensi model dalam mempelajari
pola pelabelan leksikon.

Preprocessing meliputi text cleaning, case folding, normalisasi, tokenisasi,
stopword removal, dan stemming Sastrawi. Evaluasi juga mencakup classification
report dan confusion matrix.

Angka dan metode di atas dirangkum dari buku TA pemilik, khususnya abstrak,
Bab IV bagian 4.7–4.8, dan Bab V.

## Berkas program yang tersedia

Repositori ini memuat skrip pengumpulan data yang dibagikan pemilik.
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

## Cakupan kode

Kode yang tersedia adalah tahap pengumpulan ulasan. Konfigurasi berkas yang
dibagikan masih menggunakan Instagram dan 100 ulasan sebagaimana tabel di atas.
Kode preprocessing, pelatihan model, dan evaluasi dari penelitian lengkap
belum disertakan di repositori.
