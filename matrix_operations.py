# ==========================================================
# PROJE ADI : MatrixLab Pro
# DOSYA     : matrix_operations.py
# AÇIKLAMA  : Temel matris işlemlerini gerçekleştiren modül
# ==========================================================

from exceptions import (
    MatrixDimensionError,
    NonSquareMatrixError,
    InvalidMatrixError
)


# ----------------------------------------------------------
# 1. MATRİS DOĞRULAMA
# ----------------------------------------------------------

def matrisi_dogrula(matris):
    """
    Matrisin geçerli olup olmadığını kontrol eder.

    Kontroller:
    - Matris boş olmamalı.
    - Matris liste yapısında olmalı.
    - Satırlar liste olmalı.
    - Bütün satırlar aynı sayıda elemana sahip olmalı.
    - Matris elemanları sayısal olmalı.
    """

    if not isinstance(matris, list) or len(matris) == 0:
        raise InvalidMatrixError("Matris boş veya geçersiz.")

    if not all(isinstance(satir, list) for satir in matris):
        raise InvalidMatrixError("Matris satırları liste olmalıdır.")

    sutun_sayisi = len(matris[0])

    if sutun_sayisi == 0:
        raise InvalidMatrixError("Matrisin sütunları boş olamaz.")

    for satir in matris:

        if len(satir) != sutun_sayisi:
            raise InvalidMatrixError(
                "Matrisin bütün satırları aynı uzunlukta olmalıdır."
            )

        for eleman in satir:

            if isinstance(eleman, bool) or not isinstance(eleman, (int, float)):
                raise InvalidMatrixError(
                    "Matris elemanları sayısal olmalıdır."
                )

    return True


# ----------------------------------------------------------
# 2. MATRİS BOYUTUNU BULMA
# ----------------------------------------------------------

def matris_boyutu(matris):
    """
    Matrisin satır ve sütun sayısını döndürür.
    """

    matrisi_dogrula(matris)

    satir = len(matris)
    sutun = len(matris[0])

    return satir, sutun


# ----------------------------------------------------------
# 3. MATRİS TOPLAMA
# ----------------------------------------------------------

def matris_topla(matris_a, matris_b):
    """
    Aynı boyuttaki iki matrisi toplar.
    """

    matrisi_dogrula(matris_a)
    matrisi_dogrula(matris_b)

    satir_a, sutun_a = matris_boyutu(matris_a)
    satir_b, sutun_b = matris_boyutu(matris_b)

    if satir_a != satir_b or sutun_a != sutun_b:
        raise MatrixDimensionError(
            "Toplama için matrislerin boyutları eşit olmalıdır."
        )

    sonuc = []

    for i in range(satir_a):

        yeni_satir = []

        for j in range(sutun_a):

            toplam = matris_a[i][j] + matris_b[i][j]
            yeni_satir.append(toplam)

        sonuc.append(yeni_satir)

    return sonuc


# ----------------------------------------------------------
# 4. MATRİS ÇARPMA
# ----------------------------------------------------------

def matris_carp(matris_a, matris_b):
    """
    İki matrisi matematiksel çarpma kuralına göre çarpar.
    """

    matrisi_dogrula(matris_a)
    matrisi_dogrula(matris_b)

    satir_a, sutun_a = matris_boyutu(matris_a)
    satir_b, sutun_b = matris_boyutu(matris_b)

    if sutun_a != satir_b:
        raise MatrixDimensionError(
            "Birinci matrisin sütun sayısı, "
            "ikinci matrisin satır sayısına eşit olmalıdır."
        )

    sonuc = []

    for i in range(satir_a):

        yeni_satir = []

        for j in range(sutun_b):

            toplam = 0

            for k in range(sutun_a):

                toplam += matris_a[i][k] * matris_b[k][j]

            yeni_satir.append(toplam)

        sonuc.append(yeni_satir)

    return sonuc


# ----------------------------------------------------------
# 5. MATRİS DEVRİK ALMA
# ----------------------------------------------------------

def matris_devrik(matris):
    """
    Matrisin satırlarını sütun, sütunlarını satır yapar.
    """

    matrisi_dogrula(matris)

    satir_sayisi, sutun_sayisi = matris_boyutu(matris)

    sonuc = []

    for j in range(sutun_sayisi):

        yeni_satir = []

        for i in range(satir_sayisi):

            yeni_satir.append(matris[i][j])

        sonuc.append(yeni_satir)

    return sonuc


# ----------------------------------------------------------
# 6. MATRİSİN ALT MATRİSİNİ OLUŞTURMA
# ----------------------------------------------------------

def alt_matris_olustur(matris, silinecek_satir, silinecek_sutun):
    """
    Belirtilen satır ve sütunu çıkararak alt matris oluşturur.
    """

    sonuc = []

    for i in range(len(matris)):

        if i == silinecek_satir:
            continue

        yeni_satir = []

        for j in range(len(matris[i])):

            if j == silinecek_sutun:
                continue

            yeni_satir.append(matris[i][j])

        sonuc.append(yeni_satir)

    return sonuc


# ----------------------------------------------------------
# 7. DETERMINANT HESAPLAMA
# ----------------------------------------------------------

def determinant_hesapla(matris):
    """
    Kare matrisin determinantını özyinelemeli
    (recursive) yöntemle hesaplar.

    1x1, 2x2 ve daha büyük kare matrisleri destekler.
    """

    matrisi_dogrula(matris)

    satir_sayisi, sutun_sayisi = matris_boyutu(matris)

    if satir_sayisi != sutun_sayisi:
        raise NonSquareMatrixError(
            "Determinant yalnızca kare matrislerde hesaplanabilir."
        )

    # 1x1 matrisin determinantı tek elemanıdır.
    if satir_sayisi == 1:
        return matris[0][0]

    # 2x2 determinant formülü:
    # (a*d) - (b*c)
    if satir_sayisi == 2:

        return (
            matris[0][0] * matris[1][1]
            - matris[0][1] * matris[1][0]
        )

    # 3x3 ve daha büyük matrislerde
    # birinci satıra göre kofaktör açılımı yapılır.

    determinant = 0

    for j in range(sutun_sayisi):

        alt_matris = alt_matris_olustur(matris, 0, j)

        isaret = (-1) ** j

        determinant += (
            isaret
            * matris[0][j]
            * determinant_hesapla(alt_matris)
        )

    return determinant
