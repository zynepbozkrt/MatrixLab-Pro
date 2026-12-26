import json

from history import (
    gecmisi_yukle,
    islem_ekle,
    gecmisi_goster,
    gecmisi_temizle,
    islem_sayisini_getir
)


def test_bos_gecmis(tmp_path):
    dosya = tmp_path / "gecmis.json"

    assert gecmisi_yukle(dosya) == []


def test_islem_ekle(tmp_path):
    dosya = tmp_path / "gecmis.json"

    matrisler = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
    sonuc = [[6, 8], [10, 12]]

    kayit = islem_ekle("Matris Toplama", matrisler, sonuc, dosya)

    assert kayit is not None
    assert kayit["islem_adi"] == "Matris Toplama"
    assert kayit["matrisler"] == matrisler
    assert kayit["sonuc"] == sonuc
    assert "tarih" in kayit


def test_gecmisi_yukle(tmp_path):
    dosya = tmp_path / "gecmis.json"

    islem_ekle("Matris Toplama", [[[1, 2]], [[3, 4]]], [[4, 6]], dosya)

    gecmis = gecmisi_yukle(dosya)

    assert len(gecmis) == 1
    assert gecmis[0]["islem_adi"] == "Matris Toplama"


def test_gecmisi_goster(tmp_path):
    dosya = tmp_path / "gecmis.json"

    islem_ekle("Matris Çarpma", [[[1, 2]]], [[3, 4]], dosya)

    gecmis = gecmisi_goster(dosya)

    assert len(gecmis) == 1
    assert gecmis[0]["islem_adi"] == "Matris Çarpma"


def test_islem_sayisini_getir(tmp_path):
    dosya = tmp_path / "gecmis.json"

    islem_ekle("Toplama", [[[1]], [[2]]], [[3]], dosya)
    islem_ekle("Çarpma", [[[2]], [[3]]], [[6]], dosya)

    assert islem_sayisini_getir(dosya) == 2


def test_gecmisi_temizle(tmp_path):
    dosya = tmp_path / "gecmis.json"

    islem_ekle("Toplama", [[[1]], [[2]]], [[3]], dosya)

    sonuc = gecmisi_temizle(dosya)

    assert sonuc is True
    assert gecmisi_yukle(dosya) == []
    assert islem_sayisini_getir(dosya) == 0


def test_json_dosyasinin_gecerliligi(tmp_path):
    dosya = tmp_path / "gecmis.json"

    islem_ekle("Toplama", [[[1]], [[2]]], [[3]], dosya)

    with open(dosya, "r", encoding="utf-8") as dosya_oku:
        veriler = json.load(dosya_oku)

    assert isinstance(veriler, list)
    assert len(veriler) == 1
