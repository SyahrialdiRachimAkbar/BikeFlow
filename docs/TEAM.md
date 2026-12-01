# Tim dan Pembagian Tanggung Jawab

Tugas mengizinkan kelompok yang terdiri dari 3–4 mahasiswa (PDF hlm. 4). Ada lima peran yang diusulkan. Tim masih menunggu persetujuan dosen atau penyesuaian susunan anggota. Pekerjaan teknis dapat berjalan. Nama, NIM, dan penugasan anggota masih menunggu konfirmasi.

| Peran yang diusulkan | Jalur utama dan rubrik | Hasil serah terima dan penerima |
| --- | --- | --- |
| Perekayasa data | `data/`, `dvc.yaml`, `src/data/` · M1, K1 | Serahkan dataset berversi, validasi, dan manifes pembagian dan pemutaran ulang kepada tim ML dan MLOps. |
| Perekayasa ML | `src/features/`, `src/models/`, `MODEL_CARD.md` · K2–K3 | Serahkan pipeline terlatih, spesifikasi masukan inferensi, metrik kualitas, ID eksekusi, dan `champion` awal kepada tim backend dan MLOps. |
| Perekayasa MLOps | `src/monitoring/`, `reports/` · K6–K7 | Gunakan label yang telah tersedia dan log backend. Serahkan pemutaran ulang, pemicu, evaluasi berpasangan, dan keputusan alias kepada tim backend dan QA. |
| Perekayasa backend | `api/`, `Dockerfile`, Compose · K4 | Sepakati skema API dengan tim ML. Sediakan log prediksi untuk MLOps dan langkah penyiapan dari awal untuk QA. |
| Perekayasa DevOps dan QA | `tests/`, `.github/`, penyiapan integrasi di README · K5 | Sepakati data uji dengan penanggung jawab komponen. Serahkan bukti lint, pengujian, build, integrasi, dan penyiapan dari awal kepada semua penanggung jawab. |

Semua anggota berbagi tanggung jawab atas dokumentasi, pengujian, peninjauan, integrasi, dan presentasi. Tetapkan penanggung jawab melalui isu GitHub dan gunakan cabang fitur masing-masing. Tinjau perubahan kontrak dengan pemilik komponen yang terdampak. Penggabungan memerlukan CI yang lulus dan peninjauan oleh manusia. Buat commit dengan cakupan yang jelas, simpan catatan peninjauan, dan catat pekerjaan setiap anggota di lembar kontribusi yang ditandatangani. Lihat [rubrik tugas](RUBRIC.md) untuk faktor kontribusi.

Pada M1, pilih koordinator dari anggota yang disetujui untuk berkomunikasi dengan dosen, mendaftarkan topik, dan mengurus pengumpulan. Tetapkan pembicara dan operator sebelum M3. Jika kelompok dibatasi empat orang, gabungkan tanggung jawab teknis setelah tim menyepakati pembagian beban yang baru.
