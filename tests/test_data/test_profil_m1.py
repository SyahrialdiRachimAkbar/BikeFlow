from zipfile import ZipFile

import pytest

from src.data.profil_m1 import profil_dataset


def test_statistik_hanya_menggunakan_data_2011(tmp_path):
    lokasi = tmp_path / "contoh.zip"
    with ZipFile(lokasi, "w") as arsip:
        arsip.writestr(
            "hour.csv",
            "dteday,hr,casual,registered,cnt\n"
            "2011-12-31,22,1,2,3\n"
            "2011-12-31,23,4,5,9\n"
            "2012-01-01,0,,,\n"
            "2012-10-01,0,1000,2000,3000\n",
        )

    hasil = profil_dataset(lokasi)

    assert hasil["sumber"]["baris"] == 4
    assert hasil["eda"]["baris"] == 2
    assert hasil["eda"]["sel_kosong_per_kolom"] == {}
    assert hasil["eda"]["cnt"] == {"minimum": 3, "median": 6, "rata_rata": 6, "maksimum": 9}


def test_profil_melaporkan_jam_hilang_duplikat_dan_label_tidak_cocok(tmp_path):
    lokasi = tmp_path / "contoh.zip"
    with ZipFile(lokasi, "w") as arsip:
        arsip.writestr(
            "hour.csv",
            "dteday,hr,casual,registered,cnt\n"
            "2011-01-01,0,1,2,3\n"
            "2011-01-01,0,1,2,4\n"
            "2011-01-01,2,1,2,3\n",
        )

    hasil = profil_dataset(lokasi)

    assert hasil["sumber"]["jam_tanpa_observasi"] == 1
    assert hasil["sumber"]["kunci_duplikat"] == 1
    assert hasil["eda"]["label_tidak_cocok"] == 1


def test_profil_memerlukan_kolom_waktu_dan_label(tmp_path):
    lokasi = tmp_path / "contoh.zip"
    with ZipFile(lokasi, "w") as arsip:
        arsip.writestr("hour.csv", "dteday,hr\n2011-01-01,0\n")

    with pytest.raises(ValueError, match="Kolom tanggal, jam, atau label"):
        profil_dataset(lokasi)
