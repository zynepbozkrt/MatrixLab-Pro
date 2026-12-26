# ==========================================================
# PROJE ADI : MatrixLab Pro
# DOSYA     : step_calculator.py
# AÇIKLAMA  : Matris işlemlerini adım adım açıklar.
# ==========================================================

from matrix_operations import (
    matrisi_dogrula,
    matris_boyutu,
    matris_topla,
    matris_carp,
    matris_devrik,
    determinant_hesapla,
    alt_matris_olustur
)


# ----------------------------------------------------------
# 1. MATRİSİ EKRANA YAZDIRMA
# ----------------------------------------------------------

def matrisi_yazdir(matris):
    """
    Matrisi düzenli bir biçimde ekrana yazdırır.
    """

    for satir in matris:
        print(satir)


# ----------------------------------------------------------
# 2. TOPLAMA İŞLEMİNİN ADIMLARINI GÖSTERME
# ----------------------------------------------------------

def toplama_adimlari(matris_a, matris_b):
    """
    Matris toplama işlemini eleman eleman açıklar.
    """

    matrisi_dogrula(matris_a)
    matrisi_dogrula(matris_b)

    satir, sutun = matris_boyutu(matris_a)

    # İşlemin geçerliliğini kontrol eder ve sonucu hesaplar.
    sonuc = matris_topla(matris_a, matris_b)

    print("\n========== TOPLAMA ADIMLARI ==========")

    print("\nBirinci Matris:")
    matrisi_yazdir(matris_a)

    print("\nİkinci Matris:")
    matrisi_yazdir(matris_b)

    print("\nHesaplama adımları:")

    for i in range(satir):

        for j in range(sutun):

            print(
                f"A[{i+1},{j+1}] + B[{i+1},{j+1}] = "
                f"{matris_a[i][j]} + {matris_b[i][j]} "
                f"= {sonuc[i][j]}"
            )

    print("\nToplama Sonucu:")
    matrisi_yazdir(sonuc)

    print("=" * 38)

    return sonuc


# ----------------------------------------------------------
# 3. ÇARPMA İŞLEMİNİN ADIMLARINI GÖSTERME
# ----------------------------------------------------------

def carpma_adimlari(matris_a, matris_b):
    """
    Matris çarpımını satır ve sütun eşleştirmeleriyle açıklar.
    """

    matrisi_dogrula(matris_a)
    matrisi_dogrula(matris_b)

    satir_a, sutun_a = matris_boyutu(matris_a)
    satir_b, sutun_b = matris_boyutu(matris_b)

    # Geçerli değilse özel istisna oluşmasını sağlar.
    sonuc = matris_carp(matris_a, matris_b)

    print("\n========== ÇARPMA ADIMLARI ==========")

    print(f"Birinci matris boyutu: {satir_a}x{sutun_a}")
    print(f"İkinci matris boyutu : {satir_b}x{sutun_b}")
    print(f"Sonuç matris boyutu  : {satir_a}x{sutun_b}")

    print("\nHesaplama adımları:")

    for i in range(satir_a):

        for j in range(sutun_b):

            carpimlar = []

            toplam = 0

            for k in range(sutun_a):

                carpim = matris_a[i][k] * matris_b[k][j]

                carpimlar.append(
                    f"({matris_a[i][k]} x {matris_b[k][j]})"
                )

                toplam += carpim

            islem = " + ".join(carpimlar)

            print(
                f"C[{i+1},{j+1}] = {islem} = {toplam}"
            )

    print("\nÇarpma Sonucu:")
    matrisi_yazdir(sonuc)

    print("=" * 38)

    return sonuc


# ----------------------------------------------------------
# 4. DEVRİK ALMA İŞLEMİNİN ADIMLARINI GÖSTERME
# ----------------------------------------------------------

def devrik_adimlari(matris):
    """
    Matrisin satır ve sütun değişimini açıklar.
    """

    matrisi_dogrula(matris)

    satir, sutun = matris_boyutu(matris)

    sonuc = matris_devrik(matris)

    print("\n========== DEVRİK ALMA ADIMLARI ==========")

    print("\nOrijinal Matris:")
    matrisi_yazdir(matris)

    print("\nSatır ve sütunlar yer değiştiriyor:")

    for i in range(satir):

        for j in range(sutun):

            print(
                f"A[{i+1},{j+1}] -> "
                f"A^T[{j+1},{i+1}] = {matris[i][j]}"
            )

    print("\nDevrik Matris:")
    matrisi_yazdir(sonuc)

    print("=" * 38)

    return sonuc


# ----------------------------------------------------------
# 5. DETERMINANT İŞLEMİNİN ADIMLARINI GÖSTERME
# ----------------------------------------------------------

def determinant_adimlari(matris):
    """
    Determinant hesaplamasını ara işlemleriyle açıklar.

    1x1 ve 2x2 matrisler için temel formülleri,
    daha büyük matrisler için kofaktör açılımını gösterir.
    """

    matrisi_dogrula(matris)

    satir, sutun = matris_boyutu(matris)

    # Kare olmayan matrislerde özel istisna oluşur.
    sonuc = determinant_hesapla(matris)

    print("\n========== DETERMINANT ADIMLARI ==========")

    print("\nİşleme alınan matris:")
    matrisi_yazdir(matris)

    print("\nHesaplama aşamaları:")

    determinant_adimlarini_hesapla(matris, 0)

    print(f"\nSONUÇ: Determinant = {sonuc}")

    print("=" * 42)

    return sonuc


# ----------------------------------------------------------
# 6. DETERMINANT ARA İŞLEMLERİNİ HESAPLAMA
# ----------------------------------------------------------

def determinant_adimlarini_hesapla(matris, seviye):
    """
    Determinantın özyinelemeli hesaplama adımlarını
    girinti kullanarak ekrana yazdırır.
    """

    boyut = len(matris)

    girinti = "    " * seviye

    # 1x1 matris
    if boyut == 1:

        sonuc = matris[0][0]

        print(
            f"{girinti}1x1 determinant = {sonuc}"
        )

        return sonuc

    # 2x2 matris
    if boyut == 2:

        a = matris[0][0]
        b = matris[0][1]
        c = matris[1][0]
        d = matris[1][1]

        sonuc = a * d - b * c

        print(
            f"{girinti}2x2 determinant = "
            f"({a} x {d}) - ({b} x {c}) = {sonuc}"
        )

        return sonuc

    # 3x3 ve daha büyük matrisler
    toplam = 0

    print(
        f"{girinti}{boyut}x{boyut} determinant için "
        "birinci satıra göre kofaktör açılımı:"
    )

    for j in range(boyut):

        eleman = matris[0][j]

        isaret = (-1) ** j

        alt_matris = alt_matris_olustur(matris, 0, j)

        print(
            f"\n{girinti}A[1,{j+1}] = {eleman}"
        )

        print(
            f"{girinti}İşaret = {isaret}"
        )

        print(f"{girinti}Alt matris:")

        for alt_satir in alt_matris:
            print(f"{girinti}{alt_satir}")

        alt_determinant = determinant_adimlarini_hesapla(
            alt_matris,
            seviye + 1
        )

        katkı = isaret * eleman * alt_determinant

        print(
            f"{girinti}Katkı = "
            f"{isaret} x {eleman} x "
            f"{alt_determinant} = {katkı}"
        )

        toplam += katkı

    print(
        f"\n{girinti}Toplam determinant = {toplam}"
    )

    return toplam
