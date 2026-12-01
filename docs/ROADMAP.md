# Tahapan Pengerjaan

| Tahap | Waktu penilaian | Pekerjaan dan bukti penyelesaian |
| --- | --- | --- |
| M1 Proposal | Minggu 13 | Konfirmasi topik dan calon pengguna, pembagian tanggung jawab, dataset dan lisensi, rancangan pemutaran ulang, MAE, serta rancangan kriteria promosi. Serahkan proposal maksimal 2 halaman yang memuat diagram pipeline. |
| M2 Progres | Minggu 14 | Selesaikan K1–K4. Beri versi dan validasi data, tetapkan pembagian data, catat eksekusi model pembanding dan penyetelan, daftarkan alias, serta buktikan endpoint kesehatan dan prediksi melalui Compose. Mulai pengujian K5 dan CI pada tahap ini. |
| M3 Final | Minggu 15 | Selesaikan K5–K7. Laporkan drift dan kinerja, putar ulang data, latih ulang model, ukur hasil berpasangan v1/v2, demonstrasikan kriteria promosi dan versi yang aktif, serta reproduksi penyiapan dari awal di komputer kedua. Siapkan berkas pengumpulan dan bukti latihan. |

## Urutan implementasi awal

1. Konfirmasi ukuran tim yang disetujui, topik, dan pembagian tugas, lalu tentukan repositori GitHub bersama. Buka isu untuk peninjauan kontrak dan verifikasi hash dataset, jumlah baris, serta cakupan kronologis sebelum menetapkan batas pembagian data K1.
2. Setelah serah terima disepakati, buat model pembanding dan pelacakannya, tambahkan skema API serta data uji pengembangan, dan siapkan pemeriksaan lint, pengujian, dan build di CI. Penanggung jawab dapat mengerjakan bagian masing-masing secara paralel.
3. Integrasikan `champion` yang telah dilatih dan buktikan bahwa Compose dapat berjalan dari awal. Tambahkan pemutaran ulang, laporan, dan pelatihan ulang berdasarkan kriteria. Lakukan latihan demo sebelum mengambil fitur bonus.

## Daftar periksa pengumpulan

Sesuai halaman 14–16 dan 20 PDF tugas, buat tag atau rilis GitHub `v1.0` sebelum tenggat. Kumpulkan URL repositori, laporan teknis PDF maksimal 10 halaman, presentasi PDF 10–15 slide, tautan video demo berdurasi 5–7 menit di YouTube (tidak tercantum) atau Google Drive, dan lembar kontribusi yang memuat peran serta persentase dan telah ditandatangani. Satu perwakilan mengumpulkan sesuai arahan dosen. Gunakan `MLOPS_Kel<XX>_<JudulSingkat>_<Jenis>.pdf` sebagai pola nama PDF. Denda keterlambatan adalah 10 poin per hari hingga 3 hari, lalu nilai menjadi nol. Konfirmasikan tanggal dan tautan pengumpulan kepada dosen.
