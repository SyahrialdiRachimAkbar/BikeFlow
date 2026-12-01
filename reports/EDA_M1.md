# EDA BikeFlow — Minggu 13

**Penanggung jawab** Aldi, Data Engineer · M1 dan persiapan K1

Pada data 2011, median penyewaan mencapai **354 pada pukul 17.00** dan **5 pada pukul 04.00**. Perbedaan ini mendukung penggunaan jam sebagai fitur awal. Ada **115 dari 8.760 jam kalender (1,31%)** tanpa observasi, sehingga jam yang kosong perlu ditangani saat pembagian data dan pengujian.

## Sumber dan cakupan

- Arsip asli UCI Bike Sharing berlisensi CC BY 4.0. Angka **17.379 baris** dan **17 kolom** berasal dari `hour.csv` yang diunduh. Katalog UCI mencantumkan 17.389 observasi. Gunakan jumlah dari berkas yang dipakai dan catat selisihnya dalam dokumentasi. [Arsip, checksum, dan atribusi](../data/README.md)
- Satu observasi mewakili jumlah penyewaan dalam satu jam untuk seluruh sistem Capital Bikeshare. Kunci waktunya adalah `dteday` dan `hr`. Jam mengikuti kalender lokal sumber. Konversi ke UTC dan penanganan waktu musim panas belum ditetapkan.
- EDA menggunakan **8.645 baris** dari 1 Januari hingga 31 Desember 2011. Untuk 2012, skrip hanya memeriksa kunci tanggal dan jam sebagai metadata sumber. Data uji akhir disisihkan untuk evaluasi terpisah sesuai [kontrak antarkomponen](../docs/CONTRACTS.md).

## Pemeriksaan awal kualitas data

| Pemeriksaan | Hasil | Dampak untuk pengerjaan berikutnya |
| --- | --- | --- |
| Kunci tanggal dan jam pada arsip | 0 kunci duplikat. Cakupan teramati 1 Januari 2011 pukul 00.00 hingga 31 Desember 2012 pukul 23.00, dengan 165 jam kalender tanpa observasi. | Gunakan tanggal dan jam sebagai kunci. Uji asumsi kontinuitas sebelum membuat fitur berbasis selang waktu. |
| Kelengkapan data 2011 | 0 sel kosong pada baris yang ada. Sebanyak 115 jam kalender tidak memiliki baris. | Catat jam tanpa observasi. Hindari mengisinya dengan label penyewaan nol. |
| Tipe dan konsistensi label pada 2011 | Semua label dapat dibaca sebagai bilangan bulat nonnegatif. Pada 8.645 baris, `cnt = casual + registered`. | Gunakan `cnt` sebagai target dan keluarkan dua komponen penyusunnya dari fitur. |

## Distribusi target 2011

Pada jam yang tercatat, `cnt` berkisar **1–651** penyewaan per jam, dengan median **109** dan rata-rata **143,79**. Tabel menampilkan contoh jam rendah, pagi, siang, dan sore. Setiap median dihitung dari observasi pada jam yang sama. Skrip menghasilkan ringkasan untuk 24 jam.

| Jam lokal | Jumlah observasi | Median penyewaan |
| --- | ---: | ---: |
| 04.00 | 337 | 5 |
| 08.00 | 363 | 256 |
| 12.00 | 364 | 177 |
| 17.00 | 365 | 354 |
| 18.00 | 363 | 325 |

Cakupan pukul 04.00 lebih kecil daripada pukul 17.00. Karena median dihitung dari jam yang tercatat, hasilnya menggambarkan penyewaan pada observasi yang tersedia. Penyebab jam yang hilang belum diketahui.

## Cara mengulang

Jalankan dari akar repositori dengan Python 3.10 atau lebih baru.

```console
python src/data/profil_m1.py
python -m pytest -q tests/test_data
```

Pemeriksaan ini mendukung [proposal M1](PROPOSAL_M1.md). Validasi data otomatis, pelacakan DVC, dan penetapan manifes pembagian data masuk Minggu 14.
