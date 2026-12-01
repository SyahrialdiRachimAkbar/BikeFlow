# Dataset Bike Sharing

[Arsip asli UCI](source/bike-sharing-dataset.zip) berisi `hour.csv` (17.379 observasi), `day.csv` (731 observasi), dan `Readme.txt` dari penerbit. BikeFlow menggunakan `hour.csv` untuk memprediksi jumlah total penyewaan per jam, yaitu `cnt`.

- SHA-256 arsip adalah `b70182d0d0508e9abbb79306ce5c0cec34869000f8220175ac83d11dbe845401`.
- Data mencakup 1 Januari 2011 pukul 00.00 sampai 31 Desember 2012 pukul 23.00. Ada 165 jam kalender tanpa observasi. Setiap kombinasi tanggal dan jam pada data bersifat unik.
- Katalog UCI mencantumkan 17.389 observasi. Jumlah 17.379 dihitung dari CSV per jam di dalam arsip.

Arsip sumber dipertahankan sebagaimana diterbitkan. [EDA Minggu 13](../reports/EDA_M1.md) mendokumentasikan hasil pemeriksaan awal dan pola penyewaan pada data 2011. Pelacakan DVC dan penetapan manifes pembagian data dijadwalkan pada Minggu 14.

Fanaee-T, H. (2013). Bike Sharing [Dataset]. UCI Machine Learning Repository. [Katalog dataset](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset) · [DOI](https://doi.org/10.24432/C5W894) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
