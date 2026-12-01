# Spesifikasi Proyek BikeFlow

## Judul proyek

Implementasi Pipeline MLOps End-to-End untuk Prediksi Permintaan Sepeda Sewaan dengan Deteksi Data Drift dan Pelatihan Ulang Model Otomatis.

## Tujuan dan pengguna

Bangun alur prediksi permintaan penyewaan sepeda per jam yang dapat direproduksi. Pengguna yang diusulkan adalah perencana operasional layanan berbagi sepeda yang memerlukan estimasi permintaan per jam untuk seluruh sistem guna merencanakan jumlah petugas dan ketersediaan sepeda. Dataset hanya menyediakan target untuk seluruh sistem.

## Dataset dan target

Gunakan `hour.csv` dari UCI Bike Sharing, Hadi Fanaee-T (2013), dengan lisensi CC BY 4.0. Observasi Capital Bikeshare mencakup 2011–2012. Prediksi `cnt`, yaitu jumlah total penyewaan dalam satu jam. Berkas per jam yang diunduh berisi 17.379 observasi. Checksum arsip dan selisih jumlah observasi dengan katalog tercatat di [asal-usul dataset](../data/README.md). Pelacakan versi dengan DVC masih menunggu pengerjaan.

## Evaluasi dan batasan operasional

Usulkan MAE sebagai metrik utama, dengan RMSE dan WAPE sebagai metrik sekunder. Lihat [kontrak antarkomponen](CONTRACTS.md) untuk aturan pembagian data, pemutaran ulang, dan evaluasi. Sisihkan observasi historis secara kronologis untuk simulasi produksi. Pastikan pelatihan bisa berjalan di CPU dan verifikasi ketentuan tugas bahwa pelatihan ulang selesai dalam waktu kurang dari 15 menit. Target latihan di bawah 60 detik masih perlu dibuktikan lewat pengukuran. Siapkan image Docker, dependensi, data, dan artefak sebelum menjalankan demo utama secara luring. Bukti CI GitHub ditampilkan pada langkah demo tersendiri.

## Ruang lingkup

[Rubrik tugas](RUBRIC.md) menjelaskan alur wajib dan perangkat yang diperbolehkan. Mulai pekerjaan bonus setelah alur utama bisa didemonstrasikan dengan bukti yang dapat direproduksi.
