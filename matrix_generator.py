# ==========================================================
# PROJE ADI : MatrixLab Pro
# DOSYA     : matrix_generator.py
# AÇIKLAMA  : Rastgele matris oluşturma işlemlerini gerçekleştirir.
# ==========================================================

import random

from exceptions import InvalidMatrixError


def rastgele_matris_olustur(
    satir_sayisi,
    sutun_sayisi,
    min_deger=-10,
    max_deger=10
):
    """
    Belirtilen boyutlarda rastgele bir matris oluşturur.

    Parametreler:
    - satir_sayisi: Oluşturulacak matrisin satır sayısı.
    - sutun_sayisi: Oluşturulacak matrisin sütun sayısı.
    - min_deger: Üretilebilecek en küçük sayı.
    - max_deger: Üretilebilecek en büyük sayı.

    Dönüş:
    - Rastgele oluşturulmuş matris.
    """

    # Satır ve sütun sayısı kontrolleri
    if (
        not isinstance(satir_sayisi, int)
        or isinstance(satir_sayisi, bool)
        or satir_sayisi <= 0
    ):
        raise InvalidMatrixError(
            "Satır sayısı pozitif bir tam sayı olmalıdır."
        )

    if (
        not isinstance(sutun_sayisi, int)
        or isinstance(sutun_sayisi, bool)
        or sutun_sayisi <= 0
    ):
        raise InvalidMatrixError(
            "Sütun sayısı pozitif bir tam sayı olmalıdır."
        )

    # Sayı aralığı kontrolleri
    if (
        not isinstance(min_deger, int)
        or isinstance(min_deger, bool)
        or not isinstance(max_deger, int)
        or isinstance(max_deger, bool)
    ):
        raise InvalidMatrixError(
            "Minimum ve maksimum değerler tam sayı olmalıdır."
        )

    if min_deger > max_deger:
        raise InvalidMatrixError(
            "Minimum değer maksimum değerden büyük olamaz."
        )

    # Rastgele matris oluşturma
    matris = []

    for i in range(satir_sayisi):
        yeni_satir = []

        for j in range(sutun_sayisi):
            sayi = random.randint(min_deger, max_deger)
            yeni_satir.append(sayi)

        matris.append(yeni_satir)

    return matris


def rastgele_kare_matris_olustur(
    boyut,
    min_deger=-10,
    max_deger=10
):
    """
    Belirtilen boyutta rastgele kare matris oluşturur.
    """
    return rastgele_matris_olustur(
        boyut,
        boyut,
        min_deger,
        max_deger
    )


def matris_yazdir(matris):
    """
    Oluşturulan matrisi düzenli biçimde ekrana yazdırır.
    """
    print("\nOluşturulan Matris:")
    print("-" * 35)

    for satir in matris:
        print("  ".join(f"{eleman:>5}" for eleman in satir))

    print("-" * 35)


def rastgele_matris_olustur_ve_goster(
    satir_sayisi,
    sutun_sayisi,
    min_deger=-10,
    max_deger=10
):
    """
    Rastgele matris oluşturur, ekrana yazdırır ve geri döndürür.
    """
    matris = rastgele_matris_olustur(
        satir_sayisi,
        sutun_sayisi,
        min_deger,
        max_deger
    )

    matris_yazdir(matris)

    return matris
