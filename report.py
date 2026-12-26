# ==========================================================
# PROJE ADI : MatrixLab Pro
# DOSYA     : report.py
# AÇIKLAMA  : İşlem geçmişini TXT ve JSON raporlarına dönüştürür.
# ==========================================================

import json
from datetime import datetime
from pathlib import Path

from history import gecmisi_yukle


def rapor_dosyasi_adi(format_adi):
    """Rapor için tarih ve saat içeren benzersiz dosya adı oluşturur."""
    zaman = datetime.now().strftime("%Y%m%d_%H%M%S")
    return Path(f"MatrixLab_Pro_Rapor_{zaman}.{format_adi}")


def txt_raporu_olustur(dosya_adi=None):
    """
    İşlem geçmişini okunabilir bir TXT raporuna dönüştürür.

    Parametre:
    - dosya_adi: Raporun kaydedileceği dosya adı.

    Dönüş:
    - Başarı durumunda oluşturulan dosyanın yolu.
    """
    gecmis = gecmisi_yukle()

    if dosya_adi is None:
        dosya_adi = rapor_dosyasi_adi("txt")

    rapor_satirlari = []

    rapor_satirlari.append("=" * 55)
    rapor_satirlari.append("             MATRIXLAB PRO")
    rapor_satirlari.append("                İŞLEM RAPORU")
    rapor_satirlari.append("=" * 55)

    rapor_satirlari.append(
        f"Rapor tarihi: {datetime.now().astimezone().isoformat(timespec='seconds')}"
    )
    rapor_satirlari.append(f"Toplam işlem sayısı: {len(gecmis)}")
    rapor_satirlari.append("-" * 55)

    if not gecmis:
        rapor_satirlari.append("Henüz kaydedilmiş işlem bulunmuyor.")

    else:
        for sira, islem in enumerate(gecmis, start=1):
            rapor_satirlari.append("")
            rapor_satirlari.append(f"İŞLEM NO: {sira}")
            rapor_satirlari.append(
                f"İşlem adı: {islem.get('islem_adi', 'Bilinmiyor')}"
            )
            rapor_satirlari.append(
                f"Tarih: {islem.get('tarih', 'Bilinmiyor')}"
            )
            rapor_satirlari.append(
                f"Kullanılan matrisler: {islem.get('matrisler', [])}"
            )
            rapor_satirlari.append(
                f"İşlem sonucu: {islem.get('sonuc', 'Bilinmiyor')}"
            )
            rapor_satirlari.append("-" * 55)

    rapor_satirlari.append("")
    rapor_satirlari.append("Rapor MatrixLab Pro tarafından oluşturulmuştur.")
    rapor_satirlari.append("=" * 55)

    try:
        with open(dosya_adi, "w", encoding="utf-8") as dosya:
            dosya.write("\n".join(rapor_satirlari))

        print(f"TXT raporu oluşturuldu: {dosya_adi}")
        return str(dosya_adi)

    except OSError as hata:
        print(f"TXT raporu oluşturulamadı: {hata}")
        return None


def json_raporu_olustur(dosya_adi=None):
    """
    İşlem geçmişini düzenli bir JSON raporuna dönüştürür.

    Parametre:
    - dosya_adi: Raporun kaydedileceği dosya adı.

    Dönüş:
    - Başarı durumunda oluşturulan dosyanın yolu.
    """
    gecmis = gecmisi_yukle()

    if dosya_adi is None:
        dosya_adi = rapor_dosyasi_adi("json")

    rapor = {
        "proje_adi": "MatrixLab Pro",
        "rapor_tarihi": datetime.now().astimezone().isoformat(
            timespec="seconds"
        ),
        "toplam_islem_sayisi": len(gecmis),
        "islemler": gecmis
    }

    try:
        with open(dosya_adi, "w", encoding="utf-8") as dosya:
            json.dump(
                rapor,
                dosya,
                ensure_ascii=False,
                indent=4
            )

        print(f"JSON raporu oluşturuldu: {dosya_adi}")
        return str(dosya_adi)

    except (OSError, TypeError, ValueError) as hata:
        print(f"JSON raporu oluşturulamadı: {hata}")
        return None


def rapor_ozetini_goster():
    """İşlem geçmişinin kısa istatistiksel özetini ekrana yazdırır."""
    gecmis = gecmisi_yukle()

    islem_turleri = {}

    for islem in gecmis:
        islem_adi = islem.get("islem_adi", "Bilinmiyor")

        if islem_adi in islem_turleri:
            islem_turleri[islem_adi] += 1
        else:
            islem_turleri[islem_adi] = 1

    print("\n" + "=" * 45)
    print("          MATRIXLAB PRO")
    print("           RAPOR ÖZETİ")
    print("=" * 45)

    print(f"Toplam işlem sayısı: {len(gecmis)}")

    if not islem_turleri:
        print("Henüz işlem kaydı bulunmuyor.")
    else:
        print("\nİşlem türlerine göre dağılım:")

        for islem_adi, adet in islem_turleri.items():
            print(f"- {islem_adi}: {adet} kez")

    print("=" * 45)

    return {
        "toplam_islem": len(gecmis),
        "islem_turleri": islem_turleri
    }
