# ==========================================================
# PROJE ADI : MatrixLab Pro
# DOSYA     : test_exceptions.py
# AÇIKLAMA  : Özel hata sınıflarının test edilmesi.
# ==========================================================

import pytest

from exceptions import (
    MatrixError,
    MatrixDimensionError,
    NonSquareMatrixError,
    InvalidMatrixError,
    hata_aciklamasi
)


# ----------------------------------------------------------
# 1. TEMEL HATA SINIFI TESTİ
# ----------------------------------------------------------

def test_matrix_error():

    hata = MatrixError("Matris hatası")

    assert isinstance(hata, Exception)
    assert str(hata) == "Matris hatası"


# ----------------------------------------------------------
# 2. BOYUT HATASI TESTİ
# ----------------------------------------------------------

def test_matrix_dimension_error():

    hata = MatrixDimensionError("Boyut hatası")

    assert isinstance(hata, MatrixError)
    assert str(hata) == "Boyut hatası"


# ----------------------------------------------------------
# 3. KARE OLMAYAN MATRİS HATASI TESTİ
# ----------------------------------------------------------

def test_non_square_matrix_error():

    hata = NonSquareMatrixError("Kare matris gerekli")

    assert isinstance(hata, MatrixError)
    assert str(hata) == "Kare matris gerekli"


# ----------------------------------------------------------
# 4. GEÇERSİZ MATRİS HATASI TESTİ
# ----------------------------------------------------------

def test_invalid_matrix_error():

    hata = InvalidMatrixError("Geçersiz matris")

    assert isinstance(hata, MatrixError)
    assert str(hata) == "Geçersiz matris"


# ----------------------------------------------------------
# 5. HATA SINIFLARININ KALITIM TESTİ
# ----------------------------------------------------------

def test_hata_siniflarinin_kalitim_iliskisi():

    assert issubclass(MatrixDimensionError, MatrixError)
    assert issubclass(NonSquareMatrixError, MatrixError)
    assert issubclass(InvalidMatrixError, MatrixError)


# ----------------------------------------------------------
# 6. HATA AÇIKLAMASI TESTLERİ
# ----------------------------------------------------------

@pytest.mark.parametrize(
    "hata, beklenen",
    [
        (
            MatrixDimensionError(),
            "Matris boyutları bu işlem için uygun değil. "
            "Satır ve sütun sayılarını kontrol edin."
        ),
        (
            NonSquareMatrixError(),
            "Bu işlem yalnızca kare matrislerde yapılabilir. "
            "Satır ve sütun sayıları eşit olmalıdır."
        ),
        (
            InvalidMatrixError(),
            "Matris geçersiz. Boş değerleri, satır uzunluklarını "
            "ve sayısal elemanları kontrol edin."
        ),
        (
            MatrixError(),
            "Matris işlemi sırasında bir hata oluştu."
        ),
        (
            ValueError(),
            "Beklenmeyen bir hata oluştu."
        )
    ]
)
def test_hata_aciklamasi(hata, beklenen):

    assert hata_aciklamasi(hata) == beklenen
