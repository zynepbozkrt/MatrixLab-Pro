# ==========================================================
# PROJE ADI : MatrixLab Pro
# DOSYA     : test_operations.py
# AÇIKLAMA  : Temel matris işlemlerinin test edilmesi.
# ==========================================================

import pytest

from matrix_operations import (
    matris_topla,
    matris_carp,
    matris_devrik,
    determinant_hesapla,
    matris_boyutu
)

from exceptions import (
    MatrixDimensionError,
    NonSquareMatrixError,
    InvalidMatrixError
)


# ----------------------------------------------------------
# 1. MATRİS TOPLAMA TESTİ
# ----------------------------------------------------------

def test_matris_toplama():

    a = [[1, 2], [3, 4]]
    b = [[5, 6], [7, 8]]

    assert matris_topla(a, b) == [
        [6, 8],
        [10, 12]
    ]


# ----------------------------------------------------------
# 2. MATRİS ÇARPMA TESTİ
# ----------------------------------------------------------

def test_matris_carpma():

    a = [[1, 2], [3, 4]]
    b = [[5, 6], [7, 8]]

    assert matris_carp(a, b) == [
        [19, 22],
        [43, 50]
    ]


# ----------------------------------------------------------
# 3. MATRİS DEVRİK ALMA TESTİ
# ----------------------------------------------------------

def test_matris_devrik():

    a = [[1, 2, 3], [4, 5, 6]]

    assert matris_devrik(a) == [
        [1, 4],
        [2, 5],
        [3, 6]
    ]


# ----------------------------------------------------------
# 4. DETERMINANT TESTİ
# ----------------------------------------------------------

def test_determinant():

    a = [[1, 2], [3, 4]]

    assert determinant_hesapla(a) == -2


# ----------------------------------------------------------
# 5. MATRİS BOYUTU TESTİ
# ----------------------------------------------------------

def test_matris_boyutu():

    a = [[1, 2, 3], [4, 5, 6]]

    assert matris_boyutu(a) == (2, 3)


# ----------------------------------------------------------
# 6. FARKLI BOYUTTA TOPLAMA HATASI
# ----------------------------------------------------------

def test_farkli_boyutta_toplama_hatasi():

    a = [[1, 2], [3, 4]]
    b = [[1, 2, 3], [4, 5, 6]]

    with pytest.raises(MatrixDimensionError):
        matris_topla(a, b)


# ----------------------------------------------------------
# 7. UYUŞMAYAN BOYUTTA ÇARPMA HATASI
# ----------------------------------------------------------

def test_uyusmayan_boyutta_carpma_hatasi():

    a = [[1, 2], [3, 4]]
    b = [[1, 2], [3, 4], [5, 6]]

    with pytest.raises(MatrixDimensionError):
        matris_carp(a, b)


# ----------------------------------------------------------
# 8. KARE OLMAYAN MATRİS DETERMINANT HATASI
# ----------------------------------------------------------

def test_kare_olmayan_matris_determinant_hatasi():

    a = [[1, 2, 3], [4, 5, 6]]

    with pytest.raises(NonSquareMatrixError):
        determinant_hesapla(a)
