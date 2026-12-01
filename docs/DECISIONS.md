# Catatan Keputusan

| ID | Status | Keputusan dan alasan |
| --- | --- | --- |
| D01 | Disetujui dalam arahan proyek | Gunakan jumlah penyewaan per jam dari UCI dan sisihkan data untuk pemutaran ulang secara kronologis. Lakukan latihan demo utama dengan aset lokal. |
| D02 | Disetujui dalam arahan proyek | Gunakan satu repositori dengan kontrak antarkomponen yang ditetapkan sejak awal, infrastruktur lokal sederhana, dan peninjauan oleh anggota tim. Tunda API eksternal langsung, Prefect, PostgreSQL, dan Kubernetes hingga ada persetujuan. |
| D04 | Usulan | Gunakan MLflow lokal dengan SQLite dan penyimpanan artefak lokal. Periksa versi MLflow, persistensi registri dan alias, serta perilaku volume Compose terlebih dahulu. |
| D05 | Usulan | Gunakan MAE sebagai metrik utama dan hanya fitur kalender untuk masukan v0. Tetapkan batas periode, pemicu, kriteria promosi, dan batas kinerja per segmen setelah meninjau [kontrak antarkomponen](CONTRACTS.md). Tetapkan ambang sebelum penyetelan atau pengukuran pada data evaluasi promosi. |
| D06 | Disetujui dosen menurut konfirmasi tim | BikeFlow dapat beranggotakan lima mahasiswa. Pendaftaran topik masih menunggu konfirmasi. Lihat [pembagian tanggung jawab](TEAM.md). |
| D07 | Usulan | Gunakan satu perintah pemutaran ulang untuk membuat laporan dan melatih ulang setelah label tersedia. Mulai dengan scikit-learn di CPU dan ukur kinerjanya sebelum menambah dependensi. |

Untuk setiap usulan yang diterima, catat penanggung jawab yang menyetujui, tanggal, alasan, bukti, dan keputusan sebelumnya yang digantikan. Laporkan hasil pengukuran secara terpisah dari ambang yang diusulkan.
