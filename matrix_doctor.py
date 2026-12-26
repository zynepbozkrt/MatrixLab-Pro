# ==========================================================
# PROJE ADI : MatrixLab Pro
# DOSYA     : matrix_doctor.py
# AÇIKLAMA  : Matrislerin matematiksel özelliklerini analiz eder.
# ==========================================================

from matrix_operations import (
    matrisi_dogrula,
    matris_boyutu,
    matris_devrik,
    determinant_hesapla
)

from exceptions import NonSquareMatrixError


# ----------------------------------------------------------
# 1. SIFIR MATRİSİ KONTROLÜ
# ----------------------------------------------------------

def sifir_matrisi_mi(matris):
    """
    Matrisin bütün elemanlarının sıfır olup olmadığını kontrol eder.
    """

    matrisi_dogrula(matris)

    for satir in matris:
        for eleman in satir:

            if eleman != 0:
                return False

    return True


# ----------------------------------------------------------
# 2. BİRİM MATRİS KONTROLÜ
# ----------------------------------------------------------

def birim_matrisi_mi(matris):
    """
    Matrisin birim matris olup olmadığını kontrol eder.

    Birim matris:
    Ana köşegen elemanları 1,
    diğer elemanları 0 olan kare matristir.
    """

    matrisi_dogrula(matris)

    satir, sutun = matris_boyutu(matris)

    if satir != sutun:
        return False

    for i in range(satir):

        for j in range(sutun):

            if i == j and matris[i][j] != 1:
                return False

            elif i != j and matris[i][j] != 0:
                return False

    return True


# ----------------------------------------------------------
# 3. KÖŞEGEN MATRİS KONTROLÜ
# ----------------------------------------------------------

def kosegen_matrisi_mi(matris):
    """
    Ana köşegen dışındaki bütün elemanların
    sıfır olup olmadığını kontrol eder.
    """

    matrisi_dogrula(matris)

    satir, sutun = matris_boyutu(matris)

    if satir != sutun:
        return False

    for i in range(satir):

        for j in range(sutun):

            if i != j and matris[i][j] != 0:
                return False

    return True


# ----------------------------------------------------------
# 4. SİMETRİK MATRİS KONTROLÜ
# ----------------------------------------------------------

def simetrik_matrisi_mi(matris):
    """
    Matrisin devriğinin kendisine eşit olup olmadığını kontrol eder.
    """

    matrisi_dogrula(matris)

    satir, sutun = matris_boyutu(matris)

    if satir != sutun:
        return False

    devrik = matris_devrik(matris)

    return matris == devrik


# ----------------------------------------------------------
# 5. SIFIR SATIRLARINI BULMA
# ----------------------------------------------------------

def sifir_satirlarini_bul(matris):
    """
    Tamamı sıfır olan satırların numaralarını bulur.

    Satır numaraları kullanıcıya 1'den başlayarak gösterilir.
    """

    matrisi_dogrula(matris)

    sifir_satirlar = []

    for i in range(len(matris)):

        if all(eleman == 0 for eleman in matris[i]):
            sifir_satirlar.append(i + 1)

    return sifir_satirlar


# ----------------------------------------------------------
# 6. ANA KÖŞEGEN ELEMANLARINI BULMA
# ----------------------------------------------------------

def kosegen_elemanlari(matris):
    """
    Ana köşegen üzerindeki elemanları liste olarak döndürür.
    """

    matrisi_dogrula(matris)

    satir, sutun = matris_boyutu(matris)

    elemanlar = []

    for i in range(min(satir, sutun)):

        elemanlar.append(matris[i][i])

    return elemanlar


# ----------------------------------------------------------
# 7. MATRİSİN GENEL ANALİZİNİ OLUŞTURMA
# ----------------------------------------------------------

def matris_analiz_et(matris):
    """
    Girilen matrisi bütün özellikleriyle analiz eder
    ve sonuçları sözlük (dictionary) biçiminde döndürür.
    """

    matrisi_dogrula(matris)

    satir, sutun = matris_boyutu(matris)

    kare_mi = satir == sutun

    # Matrisin temel özellikleri
    analiz = {
        "boyut": f"{satir}x{sutun}",
        "satir_sayisi": satir,
        "sutun_sayisi": sutun,
        "kare_mi": kare_mi,
        "simetrik_mi": simetrik_matrisi_mi(matris),
        "kosegen_mi": kosegen_matrisi_mi(matris),
        "birim_mi": birim_matrisi_mi(matris),
        "sifir_mi": sifir_matrisi_mi(matris),
        "sifir_satirlari": sifir_satirlarini_bul(matris),
        "kosegen_elemanlari": kosegen_elemanlari(matris),
        "determinant": None
    }

    # Determinant yalnızca kare matrislerde hesaplanır.
    if kare_mi:

        analiz["determinant"] = determinant_hesapla(matris)

    return analiz


# ----------------------------------------------------------
# 8. ANALİZ RAPORU OLUŞTURMA
# ----------------------------------------------------------

def analiz_raporu_yazdir(matris):
    """
    Matris analizini kullanıcıya düzenli bir rapor halinde gösterir.
    """

    analiz = matris_analiz_et(matris)

    print("\n" + "=" * 45)
    print("             MATRIX DOCTOR")
    print("          MATRİS ANALİZ RAPORU")
    print("=" * 45)

    print(f"Matris boyutu       : {analiz['boyut']}")
    print(f"Satır sayısı        : {analiz['satir_sayisi']}")
    print(f"Sütun sayısı        : {analiz['sutun_sayisi']}")

    print("-" * 45)

    print(f"Kare matris         : {'Evet' if analiz['kare_mi'] else 'Hayır'}")
    print(f"Simetrik matris     : {'Evet' if analiz['simetrik_mi'] else 'Hayır'}")
    print(f"Köşegen matris      : {'Evet' if analiz['kosegen_mi'] else 'Hayır'}")
    print(f"Birim matris        : {'Evet' if analiz['birim_mi'] else 'Hayır'}")
    print(f"Sıfır matrisi       : {'Evet' if analiz['sifir_mi'] else 'Hayır'}")

    print("-" * 45)

    print(f"Ana köşegen        : {analiz['kosegen_elemanlari']}")
    print(f"Sıfır satırları     : {analiz['sifir_satirlari']}")

    if analiz["determinant"] is not None:
        print(f"Determinant         : {analiz['determinant']}")
    else:
        print("Determinant         : Hesaplanamaz (Kare değil)")

    print("-" * 45)

    # Matrisin genel yorumunu oluşturma
    if analiz["birim_mi"]:
        print("ANALİZ: Bu matris birim matristir.")

    elif analiz["sifir_mi"]:
        print("ANALİZ: Bu matris sıfır matrisidir.")

    elif analiz["kosegen_mi"]:
        print("ANALİZ: Bu matris köşegen matristir.")

    elif analiz["simetrik_mi"]:
        print("ANALİZ: Bu matris simetrik matristir.")

    else:
        print("ANALİZ: Matris genel matris özelliklerine sahiptir.")

    print("=" * 45)

    return analiz
