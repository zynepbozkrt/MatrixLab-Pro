# ==========================================================
# PROJE ADI : MatrixLab Pro
# DOSYA     : main.py
# AÇIKLAMA  : MatrixLab Pro ana uygulama ve kullanıcı menüsü.
# ==========================================================

# ----------------------------------------------------------
# 1. MODÜLLERİN İÇE AKTARILMASI
# ----------------------------------------------------------

from matrix_operations import (
    matrisi_dogrula,
    matris_topla,
    matris_carp,
    matris_devrik,
    determinant_hesapla
)

from matrix_generator import (
    rastgele_matris_olustur_ve_goster
)

from matrix_doctor import (
    analiz_raporu_yazdir
)

from step_calculator import (
    toplama_adimlari,
    carpma_adimlari,
    devrik_adimlari,
    determinant_adimlari
)

from history import (
    islem_ekle,
    gecmisi_goster,
    gecmisi_temizle,
    islem_sayisini_getir
)

from report import (
    txt_raporu_olustur,
    json_raporu_olustur,
    rapor_ozetini_goster
)

from exceptions import (
    MatrixError,
    MatrixDimensionError,
    NonSquareMatrixError,
    InvalidMatrixError
)


# ----------------------------------------------------------
# 2. PROGRAMIN GENEL DEĞİŞKENLERİ
# ----------------------------------------------------------

matris_a = None
matris_b = None


# ----------------------------------------------------------
# 3. EKRAN VE BAŞLIK FONKSİYONLARI
# ----------------------------------------------------------

def ekrani_temizle():
    """
    Terminal ekranını görsel olarak ayırır.
    """
    print("\n" * 2)


def baslik_goster():
    """
    Programın ana başlığını gösterir.
    """
    print("=" * 55)
    print("                  MATRIXLAB PRO")
    print("             MATRİS İŞLEM SİSTEMİ")
    print("=" * 55)


# ----------------------------------------------------------
# 4. MATRİS GÖRÜNTÜLEME
# ----------------------------------------------------------

def matrisi_goster(matris, isim="Matris"):
    """
    Matrisi düzenli biçimde ekrana yazdırır.
    """

    if matris is None:
        print(f"{isim}: Henüz oluşturulmadı.")
        return

    print(f"\n{isim}:")
    print("-" * 35)

    for satir in matris:
        print("  ".join(f"{eleman:>8}" for eleman in satir))

    print("-" * 35)


def mevcut_matrisleri_goster():
    """
    A ve B matrislerinin mevcut durumunu gösterir.
    """

    matrisi_goster(matris_a, "A Matrisi")
    matrisi_goster(matris_b, "B Matrisi")


# ----------------------------------------------------------
# 5. SAYISAL DEĞER OKUMA
# ----------------------------------------------------------

def sayi_oku(mesaj):
    """
    Kullanıcıdan tam sayı veya ondalıklı sayı alır.
    """

    while True:

        try:
            return float(input(mesaj))

        except ValueError:
            print("Hata: Lütfen geçerli bir sayı giriniz.")


def pozitif_tam_sayi_oku(mesaj):
    """
    Pozitif bir tam sayı alınmasını sağlar.
    """

    while True:

        try:
            deger = int(input(mesaj))

            if deger <= 0:
                print("Sayı sıfırdan büyük olmalıdır.")
                continue

            return deger

        except ValueError:
            print("Lütfen pozitif bir tam sayı giriniz.")


# ----------------------------------------------------------
# 6. MANUEL MATRİS OLUŞTURMA
# ----------------------------------------------------------

def manuel_matris_olustur():
    """
    Kullanıcının girdiği değerlere göre matris oluşturur.
    """

    satir_sayisi = pozitif_tam_sayi_oku(
        "Satır sayısını giriniz: "
    )

    sutun_sayisi = pozitif_tam_sayi_oku(
        "Sütun sayısını giriniz: "
    )

    matris = []

    print("\nMatris elemanlarını giriniz.")

    for i in range(satir_sayisi):

        satir = []

        for j in range(sutun_sayisi):

            deger = sayi_oku(
                f"{i + 1}. satır {j + 1}. sütun: "
            )

            satir.append(deger)

        matris.append(satir)

    matrisi_dogrula(matris)

    return matris


# ----------------------------------------------------------
# 7. MATRİS OLUŞTURMA MENÜSÜ
# ----------------------------------------------------------

def matris_olustur():
    """
    Manuel veya rastgele matris oluşturulmasını sağlar.
    """

    global matris_a, matris_b

    print("\n========== MATRİS OLUŞTURMA ==========")
    print("1. A Matrisi oluştur")
    print("2. B Matrisi oluştur")
    print("0. Ana menüye dön")

    secim = input("\nSeçiminiz: ").strip()

    if secim == "0":
        return

    if secim not in ("1", "2"):
        print("Geçersiz seçim!")
        return

    print("\nOluşturma yöntemi:")
    print("1. Manuel oluştur")
    print("2. Rastgele oluştur")

    yontem = input("\nSeçiminiz: ").strip()

    if yontem == "1":

        matris = manuel_matris_olustur()

    elif yontem == "2":

        satir = pozitif_tam_sayi_oku(
            "Satır sayısı: "
        )

        sutun = pozitif_tam_sayi_oku(
            "Sütun sayısı: "
        )

        min_deger = int(input("Minimum değer: "))
        max_deger = int(input("Maksimum değer: "))

        matris = rastgele_matris_olustur_ve_goster(
            satir,
            sutun,
            min_deger,
            max_deger
        )

    else:
        print("Geçersiz seçim!")
        return

    if secim == "1":
        matris_a = matris
        print("\nA Matrisi başarıyla oluşturuldu.")

    else:
        matris_b = matris
        print("\nB Matrisi başarıyla oluşturuldu.")

    matrisi_goster(
        matris,
        "Oluşturulan Matris"
    )


# ----------------------------------------------------------
# 8. MATRİS İŞLEMLERİNİ GEÇMİŞE KAYDETME
# ----------------------------------------------------------

def islemi_kaydet(islem_adi, matrisler, sonuc):
    """
    Gerçekleştirilen işlemi history.py modülüne kaydeder.
    """

    try:

        kayit = islem_ekle(
            islem_adi,
            matrisler,
            sonuc
        )

        if kayit is not None:
            print("\nİşlem geçmişine kaydedildi.")

        else:
            print("\nİşlem geçmişine kaydedilemedi.")

    except (OSError, TypeError, ValueError) as hata:

        print(f"Geçmiş kaydedilemedi: {hata}")


# ----------------------------------------------------------
# 9. TOPLAMA İŞLEMİ
# ----------------------------------------------------------

def toplama_yap():
    """
    A ve B matrislerini toplar.
    """

    if matris_a is None or matris_b is None:
        print("Önce A ve B matrislerini oluşturmalısınız.")
        return

    sonuc = matris_topla(matris_a, matris_b)

    print("\nToplama Sonucu:")
    matrisi_goster(sonuc)

    islemi_kaydet(
        "Matris Toplama",
        [matris_a, matris_b],
        sonuc
    )


# ----------------------------------------------------------
# 10. ÇARPMA İŞLEMİ
# ----------------------------------------------------------

def carpma_yap():
    """
    A ve B matrislerini çarpar.
    """

    if matris_a is None or matris_b is None:
        print("Önce A ve B matrislerini oluşturmalısınız.")
        return

    sonuc = matris_carp(matris_a, matris_b)

    print("\nÇarpma Sonucu:")
    matrisi_goster(sonuc)

    islemi_kaydet(
        "Matris Çarpma",
        [matris_a, matris_b],
        sonuc
    )


# ----------------------------------------------------------
# 11. DEVRİK ALMA İŞLEMİ
# ----------------------------------------------------------

def devrik_al():
    """
    Seçilen matrisin devriğini hesaplar.
    """

    matris = matris_sec()

    if matris is None:
        return

    sonuc = matris_devrik(matris)

    print("\nDevrik Matris:")
    matrisi_goster(sonuc)

    islemi_kaydet(
        "Matris Devrik Alma",
        [matris],
        sonuc
    )


# ----------------------------------------------------------
# 12. DETERMINANT HESAPLAMA
# ----------------------------------------------------------

def determinant_hesapla_menu():
    """
    Seçilen matrisin determinantını hesaplar.
    """

    matris = matris_sec()

    if matris is None:
        return

    sonuc = determinant_hesapla(matris)

    print(f"\nDeterminant sonucu: {sonuc}")

    islemi_kaydet(
        "Determinant Hesaplama",
        [matris],
        sonuc
    )


# ----------------------------------------------------------
# 13. MATRİS SEÇME FONKSİYONU
# ----------------------------------------------------------

def matris_sec():
    """
    Kullanıcının A veya B matrisini seçmesini sağlar.
    """

    print("\nMatris seçiniz:")
    print("1. A Matrisi")
    print("2. B Matrisi")
    print("0. Geri dön")

    secim = input("\nSeçiminiz: ").strip()

    if secim == "1":

        if matris_a is None:
            print("A Matrisi henüz oluşturulmadı.")
            return None

        return matris_a

    elif secim == "2":

        if matris_b is None:
            print("B Matrisi henüz oluşturulmadı.")
            return None

        return matris_b

    elif secim == "0":
        return None

    else:
        print("Geçersiz seçim!")
        return None


# ----------------------------------------------------------
# 14. MATRIX DOCTOR
# ----------------------------------------------------------

def matrix_doctor_calistir():
    """
    Seçilen matrisin matematiksel analizini gerçekleştirir.
    """

    matris = matris_sec()

    if matris is None:
        return

    analiz_raporu_yazdir(matris)


# ----------------------------------------------------------
# 15. STEP CALCULATOR
# ----------------------------------------------------------

def step_calculator_calistir():
    """
    Matris işlemlerini adım adım gösterir.
    """

    print("\n========== STEP CALCULATOR ==========")

    print("1. Toplama adımları")
    print("2. Çarpma adımları")
    print("3. Devrik alma adımları")
    print("4. Determinant adımları")
    print("0. Ana menüye dön")

    secim = input("\nSeçiminiz: ").strip()

    if secim == "1":

        if matris_a is None or matris_b is None:
            print("Önce A ve B matrislerini oluşturmalısınız.")
            return

        sonuc = toplama_adimlari(matris_a, matris_b)

        islemi_kaydet(
            "Adım Adım Matris Toplama",
            [matris_a, matris_b],
            sonuc
        )

    elif secim == "2":

        if matris_a is None or matris_b is None:
            print("Önce A ve B matrislerini oluşturmalısınız.")
            return

        sonuc = carpma_adimlari(matris_a, matris_b)

        islemi_kaydet(
            "Adım Adım Matris Çarpma",
            [matris_a, matris_b],
            sonuc
        )

    elif secim == "3":

        matris = matris_sec()

        if matris is None:
            return

        sonuc = devrik_adimlari(matris)

        islemi_kaydet(
            "Adım Adım Devrik Alma",
            [matris],
            sonuc
        )

    elif secim == "4":

        matris = matris_sec()

        if matris is None:
            return

        sonuc = determinant_adimlari(matris)

        islemi_kaydet(
            "Adım Adım Determinant",
            [matris],
            sonuc
        )

    elif secim == "0":
        return

    else:
        print("Geçersiz seçim!")


# ----------------------------------------------------------
# 16. İŞLEM GEÇMİŞİ
# ----------------------------------------------------------

def islem_gecmisini_goster():
    """
    Önceden gerçekleştirilen işlemleri gösterir.
    """

    print("\n========== İŞLEM GEÇMİŞİ ==========")

    gecmisi_goster()

    print(
        f"\nToplam işlem sayısı: {islem_sayisini_getir()}"
    )


def islem_gecmisini_temizle():
    """
    Kullanıcının onayıyla işlem geçmişini temizler.
    """

    print("\nİşlem geçmişi temizlenecek.")

    onay = input(
        "Devam etmek istiyor musunuz? (E/H): "
    ).strip().upper()

    if onay == "E":

        sonuc = gecmisi_temizle()

        if sonuc:
            print("İşlem geçmişi temizlendi.")

        else:
            print("İşlem geçmişi temizlenemedi.")

    else:
        print("Temizleme işlemi iptal edildi.")


# ----------------------------------------------------------
# 17. RAPORLAMA İŞLEMLERİ
# ----------------------------------------------------------

def txt_raporu_olustur_menu():
    """
    İşlem geçmişinden TXT raporu oluşturur.
    """

    yol = txt_raporu_olustur()

    if yol:
        print(f"\nTXT raporu oluşturuldu: {yol}")

    else:
        print("TXT raporu oluşturulamadı.")


def json_raporu_olustur_menu():
    """
    İşlem geçmişinden JSON raporu oluşturur.
    """

    yol = json_raporu_olustur()

    if yol:
        print(f"\nJSON raporu oluşturuldu: {yol}")

    else:
        print("JSON raporu oluşturulamadı.")


# ----------------------------------------------------------
# 18. ANA MENÜ
# ----------------------------------------------------------

def menu_goster():
    """
    Kullanıcıya ana menüyü gösterir.
    """

    print("\n" + "=" * 55)
    print("                 ANA MENÜ")
    print("=" * 55)

    print("1. Matris oluştur")
    print("2. İki matrisi topla")
    print("3. İki matrisi çarp")
    print("4. Matrisin devriğini al")
    print("5. Determinant hesapla")
    print("6. Matrix Doctor - Matris analizi")
    print("7. Step Calculator - Adım adım işlemler")
    print("8. İşlem geçmişini görüntüle")
    print("9. İşlem geçmişini temizle")
    print("10. TXT raporu oluştur")
    print("11. JSON raporu oluştur")
    print("12. Rapor özetini görüntüle")
    print("13. Mevcut matrisleri görüntüle")
    print("0. Programdan çık")

    print("=" * 55)


# ----------------------------------------------------------
# 19. ANA PROGRAM
# ----------------------------------------------------------

def main():
    """
    MatrixLab Pro uygulamasını başlatır ve menüyü yönetir.
    """

    print("\nMatrixLab Pro uygulamasına hoş geldiniz!")

    while True:

        menu_goster()

        secim = input(
            "\nYapmak istediğiniz işlemi seçiniz: "
        ).strip()

        try:

            if secim == "1":
                matris_olustur()

            elif secim == "2":
                toplama_yap()

            elif secim == "3":
                carpma_yap()

            elif secim == "4":
                devrik_al()

            elif secim == "5":
                determinant_hesapla_menu()

            elif secim == "6":
                matrix_doctor_calistir()

            elif secim == "7":
                step_calculator_calistir()

            elif secim == "8":
                islem_gecmisini_goster()

            elif secim == "9":
                islem_gecmisini_temizle()

            elif secim == "10":
                txt_raporu_olustur_menu()

            elif secim == "11":
                json_raporu_olustur_menu()

            elif secim == "12":
                rapor_ozetini_goster()

            elif secim == "13":
                mevcut_matrisleri_goster()

            elif secim == "0":

                print("\nMatrixLab Pro kapatılıyor...")
                print("Bizi tercih ettiğiniz için teşekkürler.")
                break

            else:
                print("\nGeçersiz seçim! Tekrar deneyiniz.")

        except MatrixError as hata:

            print(f"\nMatris hatası: {hata}")

        except (ValueError, TypeError) as hata:

            print(f"\nGirdi hatası: {hata}")

        except OSError as hata:

            print(f"\nDosya işlemi hatası: {hata}")

        except Exception as hata:

            print(f"\nBeklenmeyen bir hata oluştu: {hata}")


# ----------------------------------------------------------
# 20. PROGRAMIN BAŞLATILMASI
# ----------------------------------------------------------

if __name__ == "__main__":
    main()
