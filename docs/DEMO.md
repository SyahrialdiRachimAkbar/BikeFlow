# Panduan Demo Langsung

Sesuai halaman 16 PDF tugas, presentasi dan demo berlangsung maksimal 15 menit secara keseluruhan, dilanjutkan dengan tanya jawab selama 5–10 menit. Semua anggota berbicara.

## Persiapan

Verifikasi penyiapan dari awal di komputer anggota tim lain. Siapkan image Docker, berkas DVC, status MLflow lokal, dan model `champion` awal sebelum latihan. Catat SHA Git, versi dataset, ID v1, ID batch pemutaran ulang, aturan pemicu dan kriteria promosi yang telah ditetapkan, serta status CI terakhir. Ukur durasi pelatihan ulang dan siapkan rekaman yang telah diperiksa. Simpan kondisi awal agar latihan dapat diulang dengan aman. Tentukan pembicara dan operator untuk setiap serah terima sesuai [pembagian tanggung jawab](TEAM.md).

## Urutan demo

1. Buka MLflow. Tampilkan riwayat eksekusi, perbandingan metrik, dan alias `champion`.
2. Panggil `POST /predict` pada API di Docker. Catat prediksi yang valid dan versi v1 yang aktif.
3. Putar ulang batch yang telah disisihkan. Tampilkan drift, kinerja berdasarkan data berlabel, cakupan sampel, dan hasil pemicu yang telah ditetapkan.
4. Tunjukkan bahwa aturan pemicu dan ketersediaan label memulai pelatihan ulang. Buka catatan eksekusi MLflow dan versi `challenger` yang dihasilkan.
5. Tampilkan kriteria promosi yang telah ditetapkan dan hasil perbandingan berpasangan v1/v2. Jika lolos, tunjukkan perubahan alias, mulai ulang API atau muat ulang model, lalu verifikasi versi baru dengan `GET /health`. Jika gagal, tunjukkan `champion` yang masih aktif dan tandai tahap promosi sebagai belum selesai.
6. Tampilkan hasil GitHub Actions yang berhasil untuk commit terakhir. Simpan URL eksekusi dan SHA yang tepat.

Setelah demo, catat waktu, ID eksekusi, laporan, versi sebelum dan sesudah promosi, durasi, serta langkah yang gagal di [status proyek](STATE.md). Jika demo langsung terganggu, gunakan rekaman cadangan dan nyatakan bahwa bukti tersebut berasal dari rekaman.
