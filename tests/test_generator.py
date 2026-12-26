import pytest

from matrix_generator import (
    rastgele_matris_olustur,
    rastgele_kare_matris_olustur
)

from exceptions import InvalidMatrixError


def test_rastgele_matris_boyutu():
    matris = rastgele_matris_olustur(3, 4)

    assert len(matris) == 3
    assert all(len(satir) == 4 for satir in matris)


def test_rastgele_matris_deger_araligi():
    matris = rastgele_matris_olustur(
        3, 3, min_deger=1, max_deger=5
    )

    for satir in matris:
        for eleman in satir:
            assert 1 <= eleman <= 5


def test_rastgele_matris_sayi_turleri():
    matris = rastgele_matris_olustur(2, 3)

    for satir in matris:
        for eleman in satir:
            assert isinstance(eleman, int)


def test_rastgele_kare_matris():
    matris = rastgele_kare_matris_olustur(4)

    assert len(matris) == 4
    assert all(len(satir) == 4 for satir in matris)


def test_sifir_satir_sayisi_gecersiz():
    with pytest.raises(InvalidMatrixError):
        rastgele_matris_olustur(0, 3)


def test_sifir_sutun_sayisi_gecersiz():
    with pytest.raises(InvalidMatrixError):
        rastgele_matris_olustur(3, 0)


def test_gecersiz_deger_araligi():
    with pytest.raises(InvalidMatrixError):
        rastgele_matris_olustur(
            2, 2, min_deger=10, max_deger=1
        )
