"""Profil eksploratif arsip UCI untuk proposal BikeFlow."""

import argparse
import csv
import json
from collections import Counter, defaultdict
from datetime import date
from hashlib import sha256
from io import BytesIO, TextIOWrapper
from pathlib import Path
from statistics import mean, median
from zipfile import ZipFile

AWAL_EDA = date(2011, 1, 1)
AKHIR_EDA = date(2012, 1, 1)
KOLOM_LABEL = ("casual", "registered", "cnt")
ARSIP_UCI = Path("data/source/bike-sharing-dataset.zip")


def profil_dataset(lokasi_arsip: Path) -> dict:
    """Hitung metadata arsip serta statistik label khusus periode awal."""
    isi_arsip = lokasi_arsip.read_bytes()
    kunci_sumber = Counter()
    kunci_eda = set()
    target_per_jam = defaultdict(list)
    kolom_kosong = Counter()
    label_tidak_valid = 0
    label_tidak_cocok = 0

    with (
        ZipFile(BytesIO(isi_arsip)) as arsip,
        arsip.open("hour.csv") as berkas,
        TextIOWrapper(berkas, encoding="utf-8-sig", newline="") as teks,
    ):
        pembaca = csv.DictReader(teks)
        kolom = pembaca.fieldnames or []
        if not {"dteday", "hr", *KOLOM_LABEL}.issubset(kolom):
            raise ValueError("Kolom tanggal, jam, atau label sumber tidak tersedia.")

        for baris in pembaca:
            tanggal = date.fromisoformat(baris["dteday"])
            jam = int(baris["hr"])
            if not 0 <= jam <= 23:
                raise ValueError(f"Jam lokal di luar rentang 0–23 pada {tanggal}: {jam}")
            kunci = (tanggal, jam)
            kunci_sumber[kunci] += 1
            if not AWAL_EDA <= tanggal < AKHIR_EDA:
                continue

            kunci_eda.add(kunci)
            kolom_kosong.update(
                nama for nama in kolom if not (baris.get(nama) or "").strip()
            )
            try:
                casual, registered, jumlah = (int(baris[nama]) for nama in KOLOM_LABEL)
            except (TypeError, ValueError):
                label_tidak_valid += 1
                continue
            if min(casual, registered, jumlah) < 0:
                label_tidak_valid += 1
                continue
            label_tidak_cocok += jumlah != casual + registered
            target_per_jam[jam].append(jumlah)

    semua_target = [nilai for nilai_jam in target_per_jam.values() for nilai in nilai_jam]
    if not semua_target:
        raise ValueError("Tidak ada label yang dapat diringkas pada periode EDA.")
    tanggal_awal, jam_awal = min(kunci_sumber)
    tanggal_akhir, jam_akhir = max(kunci_sumber)
    jam_sumber = (tanggal_akhir - tanggal_awal).days * 24 + jam_akhir - jam_awal + 1
    jam_eda = (AKHIR_EDA - AWAL_EDA).days * 24

    return {
        "arsip_sha256": sha256(isi_arsip).hexdigest(),
        "kolom": kolom,
        "sumber": {
            "baris": sum(kunci_sumber.values()),
            "awal": f"{tanggal_awal} {jam_awal:02d}:00",
            "akhir": f"{tanggal_akhir} {jam_akhir:02d}:00",
            "jam_tanpa_observasi": jam_sumber - len(kunci_sumber),
            "kunci_duplikat": sum(jumlah > 1 for jumlah in kunci_sumber.values()),
        },
        "eda": {
            "awal": AWAL_EDA.isoformat(),
            "akhir_eksklusif": AKHIR_EDA.isoformat(),
            "baris": sum(kunci_sumber[kunci] for kunci in kunci_eda),
            "jam_tanpa_observasi": jam_eda - len(kunci_eda),
            "jam_kalender": jam_eda,
            "sel_kosong_per_kolom": dict(kolom_kosong),
            "label_tidak_valid": label_tidak_valid,
            "label_tidak_cocok": label_tidak_cocok,
            "cnt": {
                "minimum": min(semua_target),
                "median": median(semua_target),
                "rata_rata": mean(semua_target),
                "maksimum": max(semua_target),
            },
            "per_jam": {
                jam: {"observasi": len(nilai), "median": median(nilai)}
                for jam, nilai in sorted(target_per_jam.items())
            },
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arsip", type=Path, default=ARSIP_UCI)
    argumen = parser.parse_args()
    print(json.dumps(profil_dataset(argumen.arsip), indent=2))


if __name__ == "__main__":
    main()
