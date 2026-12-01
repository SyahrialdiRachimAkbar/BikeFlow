# Proposal M1 BikeFlow

**Implementasi Pipeline MLOps End-to-End untuk Prediksi Permintaan Sepeda Sewaan dengan Deteksi Data Drift dan Pelatihan Ulang Model Otomatis**

## 1. Kelompok dan anggota

Nama kelompok **BikeFlow**

| Nama | NIM |
| --- | --- |
| Syahrialdi Rachim Akbar | 123450093 |
| Ahmad Farhan Ghani | 123450121 |
| Tanty Widiyastuti | 123450094 |
| Khansa Anyaveda Liyantri | 123450099 |
| Salsabila Putri Maharani | 123450070 |

## 2. Rumusan masalah dan pengguna

Jumlah penyewaan berubah menurut jam, hari, dan musim. BikeFlow memprediksi jumlah total penyewaan pada jam tertentu agar perencana operasional layanan berbagi sepeda dapat memperkirakan periode sibuk dan menyiapkan petugas serta ketersediaan sepeda untuk seluruh jaringan.

## 3. Dataset dan simulasi produksi

Gunakan `hour.csv` dari dataset UCI Bike Sharing karya Hadi Fanaee-T (2013), berlisensi CC BY 4.0. Berkas yang diunduh berisi **17.379 observasi per jam** dari Capital Bikeshare pada 2011–2012. Target `cnt` adalah jumlah total penyewaan per jam. Fitur awal berasal dari kalender yang sudah diketahui sebelum jam target. Kolom `casual` dan `registered` dikeluarkan karena jumlah keduanya sama dengan target. [Sumber dataset dan lisensi](https://doi.org/10.24432/C5W894) · [EDA Minggu 13](EDA_M1.md)

Usulan pembagian kronologis menggunakan data 2011 untuk pelatihan awal, Januari–Maret 2012 untuk validasi, April–Juni untuk pemutaran ulang, Juli–September untuk evaluasi promosi, dan Oktober–Desember untuk pengujian akhir. Putar ulang data April–Juni secara bertahap sebagai batch produksi simulasi. Buat prediksi sebelum label batch tersedia. Setelah label tersedia, ukur kinerja dan jalankan pelatihan ulang bila kriteria pemicu terpenuhi. Demo menggunakan arsip lokal, sehingga dapat berjalan tanpa API data eksternal. Simpan data uji akhir secara terpisah hingga pemilihan dan promosi model selesai.

## 4. Metrik dan ambang promosi

Metrik utama adalah **MAE** (*Mean Absolute Error*), yaitu rata-rata selisih absolut antara prediksi dan jumlah penyewaan aktual, dalam satuan penyewaan per jam.

Usulan ambang promosi adalah **MAE kandidat v2 minimal 5% lebih rendah** daripada MAE model aktif v1 pada observasi evaluasi promosi yang sama. Selain itu, kandidat harus lolos pengujian kualitas model dan API. Jika MAE v1 bernilai nol atau syarat promosi belum terpenuhi, pertahankan v1. Tim dan dosen perlu menyepakati ambang sebelum eksperimen.

## 5. Rencana arsitektur pipeline

```mermaid
flowchart TD
    A["Data UCI / DVC"] --> B["Validasi dan pembagian kronologis"]
    B --> C["Pelatihan dan pelacakan MLflow"]
    C --> D["Registri model: champion dan challenger"]
    D --> E["FastAPI di Docker Compose"]
    B --> F["Batch simulasi dan label yang dirilis bertahap"]
    E --> G["Pemantauan drift dan kinerja"]
    F --> G
    G -->|"Pemicu terpenuhi dan label cukup"| H["Pelatihan ulang dan evaluasi promosi"]
    H -->|"Kandidat lolos"| D
```

GitHub Actions menjalankan pengujian data, model, dan API serta memeriksa build Docker. Pelatihan ulang dirancang untuk CPU dengan target waktu kurang dari 15 menit sesuai tugas.
