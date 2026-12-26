import pytest

from matrix_doctor import (
    sifir_matrisi_mi,
    birim_matrisi_mi,
    kosegen_matrisi_mi,
    simetrik_matrisi_mi,
    sifir_satirlarini_bul,
    kosegen_elemanlari,
    matris_analiz_et
)


def test_sifir_matrisi_mi():
    assert sifir_matrisi_mi([[0, 0], [0, 0]]) is True


def test_sifir_matrisi_mi_sifir_olmayan():
    assert sifir_matrisi_mi([[1, 0], [0, 0]]) is False


def test_birim_matrisi_mi():
    assert birim_matrisi_mi([[1, 0], [0, 1]]) is True


def test_birim_matrisi_mi_birim_olmayan():
    assert birim_matrisi_mi([[1, 2], [0, 1]]) is False


def test_kosegen_matrisi_mi():
    assert kosegen_matrisi_mi([[2, 0], [0, 3]]) is True


def test_kosegen_matrisi_mi_kosegen_olmayan():
    assert kosegen_matrisi_mi([[2, 1], [0, 3]]) is False


def test_simetrik_matrisi_mi():
    assert simetrik_matrisi_mi([[1, 2], [2, 3]]) is True


def test_simetrik_matrisi_mi_simetrik_olmayan():
    assert simetrik_matrisi_mi([[1, 2], [3, 4]]) is False


def test_sifir_satirlarini_bul():
    matris = [
        [1, 2],
        [0, 0],
        [3, 4],
        [0, 0]
    ]

    assert sifir_satirlarini_bul(matris) == [2, 4]


def test_kosegen_elemanlari():
    matris = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    assert kosegen_elemanlari(matris) == [1, 5, 9]


def test_matris_analiz_et_kare_matris():
    matris = [
        [1, 0],
        [0, 1]
    ]

    analiz = matris_analiz_et(matris)

    assert analiz["boyut"] == "2x2"
    assert analiz["satir_sayisi"] == 2
    assert analiz["sutun_sayisi"] == 2
    assert analiz["kare_mi"] is True
    assert analiz["simetrik_mi"] is True
    assert analiz["kosegen_mi"] is True
    assert analiz["birim_mi"] is True
    assert analiz["sifir_mi"] is False
    assert analiz["determinant"] == 1


def test_matris_analiz_et_dikdortgen_matris():
    matris = [
        [1, 2, 3],
        [4, 5, 6]
    ]

    analiz = matris_analiz_et(matris)

    assert analiz["boyut"] == "2x3"
    assert analiz["satir_sayisi"] == 2
    assert analiz["sutun_sayisi"] == 3
    assert analiz["kare_mi"] is False
    assert analiz["simetrik_mi"] is False
    assert analiz["determinant"] is None
