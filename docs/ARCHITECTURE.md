# Arsitektur

Usulannya adalah satu repositori yang pengembangannya diawali dengan penetapan kontrak antarkomponen. Baca [kontrak antarkomponen](CONTRACTS.md) sebelum mengerjakan serah terima dan lihat [catatan keputusan](DECISIONS.md) untuk status persetujuan.

```mermaid
flowchart LR
    A["UCI hour.csv / DVC"] --> B["Validasi dan pembagian data"]
    B --> C["Pelatihan dan penyetelan / MLflow"]
    C --> D["Registri model champion dan challenger"]
    D --> E["FastAPI / Docker Compose"]
    E --> F["Log prediksi"]
    B --> G["Data khusus untuk pemutaran ulang"]
    F --> H["Laporan drift dan kinerja"]
    G --> H
    H -->|"Pemicu aktif dan label tersedia"| I["Pelatihan ulang dengan label yang telah tersedia"]
    I --> J["Evaluasi challenger dengan kriteria bersama"]
    J -->|"Jika memenuhi kriteria"| D
```

| Jalur | Tanggung jawab |
| --- | --- |
| `data/` | Penunjuk DVC untuk data mentah, asal-usul dataset, serta rujukan berversi untuk pemutaran ulang dan pembagian data |
| `src/data/`, `src/features/` | Memvalidasi dan membagi data serta menjalankan transformasi dengan pipeline bersama yang telah dilatih |
| `src/models/` | Model pembanding, pelatihan, penyetelan, evaluasi, dan registri model |
| `api/` | Endpoint FastAPI, skema Pydantic, pemuatan model lewat alias `champion`, dan log prediksi |
| `src/monitoring/` | Pemutaran ulang, laporan, pemicu, serta pengaturan alur pelatihan ulang dan promosi |
| `reports/` | Laporan drift, laporan kinerja, dan bukti perbandingan v1/v2 |
| `tests/`, `.github/` | Pengujian unit, model, API, dan integrasi, serta CI dan templat kontribusi |
| `dashboard/` | Ruang untuk antarmuka opsional yang pengerjaannya ditunda |
| `docs/` | Rubrik penilaian, kontrak proyek, rencana, dan rujukan bukti |

Mulai dengan Python, pandas, scikit-learn, Optuna, DVC, MLflow, FastAPI/Pydantic, Docker Compose, GitHub Actions, serta pytest/Ruff. Gunakan pemeriksaan skema yang eksplisit dan laporan statistik sesuai ketentuan tugas. Perbandingan awal yang diusulkan mencakup model pembanding median historis, regresi ridge, dan gradient boosting berbasis histogram dari scikit-learn. Ukur kinerja dan waktu eksekusi kandidat di CPU sebelum menambah perangkat lunak.

Gunakan satu layanan MLflow lokal dengan penyimpanan SQLite persisten dan artefak lokal setelah memeriksa kompatibilitas versi dan perilaku saat layanan dimulai ulang. Simpan prapemrosesan yang telah dilatih bersama model. Gunakan satu perintah pemutaran ulang untuk membuat laporan dan menjalankan pelatihan serta evaluasi promosi jika prasyarat terpenuhi. Simpan hasil berdasarkan batch dan versi model yang dievaluasi agar eksekusi ulang dapat menampilkan keputusan yang sama. Siapkan data, image Docker, dan artefak model yang sama untuk latihan luring.
