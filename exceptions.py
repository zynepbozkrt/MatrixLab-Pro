# ==========================================================
# PROJE ADI : MatrixLab Pro
# DOSYA     : exceptions.py
# AÇIKLAMA  : Matris işlemleri için özel hata sınıfları
# ==========================================================


class MatrixError(Exception):
    """
    MatrixLab Pro projesindeki bütün özel matris hatalarının
    temel sınıfıdır.
    """

    pass


class MatrixDimensionError(MatrixError):
    """
    Matrislerin boyutları yapılmak istenen işleme
    uygun olmadığında oluşturulur.
    """

    pass


class NonSquareMatrixError(MatrixError):
    """
    Kare matris gerektiren bir işlemde kare olmayan
    matris kullanıldığında oluşturulur.
    """

    pass


class InvalidMatrixError(MatrixError):
    """
    Matris boş olduğunda, satır uzunlukları eşit
    olmadığında veya elemanlar sayısal olmadığında
    oluşturulur.
    """

    pass


# ==========================================================
# HATA MESAJLARI
# ==========================================================

def hata_aciklamasi(hata):
    """
    Oluşan özel hatayı kullanıcıya anlaşılır bir dille açıklar.
    """

    if isinstance(hata, MatrixDimensionError):
        return (
            "Matris boyutları bu işlem için uygun değil. "
            "Satır ve sütun sayılarını kontrol edin."
        )

    elif isinstance(hata, NonSquareMatrixError):
        return (
            "Bu işlem yalnızca kare matrislerde yapılabilir. "
            "Satır ve sütun sayıları eşit olmalıdır."
        )

    elif isinstance(hata, InvalidMatrixError):
        return (
            "Matris geçersiz. Boş değerleri, satır uzunluklarını "
            "ve sayısal elemanları kontrol edin."
        )

    elif isinstance(hata, MatrixError):
        return "Matris işlemi sırasında bir hata oluştu."

    return "Beklenmeyen bir hata oluştu."
