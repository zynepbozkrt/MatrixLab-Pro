# ==========================================================
# PROJE ADI : MatrixLab Pro
# DOSYA     : history.py
# AÇIKLAMA  : Yapılan matris işlemlerini JSON dosyasında saklar.
# ==========================================================

import json
from datetime import datetime
from pathlib import Path


# İşlem geçmişinin tutulacağı dosya
GECMIS_DOSYASI = Path("islem_gecmisi.json")


def gecmisi_yukle(dosya_adi=GECMIS_DOSYASI):
    """
    Daha önce kaydedilmiş işlem geçmişini JSON dosyasından yükler.

    Dosya bulunamazsa boş liste döndürür.
    """
    dosya_yolu = Path(dosya_adi)

    if not dosya_yolu.exists():
        return []

    try:
        with open(dosya_yolu, "r", encoding="utf-8") as dosya:
            gecmis = json.load(dosya)

        if isinstance(gecmis, list):
            return gecmis

        print("Uyarı: İşlem geçmişi dosyasının biçimi geçersiz.")
        return []

    except json.JSONDecodeError:
        print("Uyarı: İşlem geçmişi dosyası okunamadı.")
        return []

    except OSError as hata:
        print(f"Dosya okunurken hata oluştu: {hata}")
        return []


def islem_ekle(islem_adi, matrisler, sonuc, dosya_adi=GECMIS_DOSYASI):
    """
    Yapılan işlemi tarih ve saat bilgisiyle JSON dosyasına kaydeder.

    Parametreler:
    - islem_adi: Yapılan işlemin adı.
    - matrisler: İşlemde kullanılan matris veya matrisler.
    - sonuc: İşlemin sonucu.
    """
    dosya_yolu = Path(dosya_adi)

    gecmis = gecmisi_yukle(dosya_yolu)

    yeni_islem = {
        "islem_adi": islem_adi,
        "matrisler": matrisler,
        "sonuc": sonuc,
        "tarih": datetime.now().astimezone().isoformat(
            timespec="seconds"
        )
    }

    gecmis.append(yeni_islem)

    try:
        with open(dosya_yolu, "w", encoding="utf-8") as dosya:
            json.dump(
                gecmis,
                dosya,
                ensure_ascii=False,
                indent=4
            )

        print(f"'{islem_adi}' işlemi geçmişe kaydedildi.")
        return yeni_islem

    except (OSError, TypeError, ValueError) as hata:
        print(f"İşlem kaydedilemedi: {hata}")
        return None


def gecmisi_goster(dosya_adi=GECMIS_DOSYASI):
    """
    Kaydedilmiş bütün işlemleri ekranda gösterir.
    İşlem listesini ayrıca geri döndürür.
    """
    gecmis = gecmisi_yukle(dosya_adi)

    print("\n" + "=" * 50)
    print("             MATRIXLAB PRO")
    print("              İŞLEM GEÇMİŞİ")
    print("=" * 50)

    if not gecmis:
        print("Henüz kaydedilmiş bir işlem bulunmuyor.")
        print("=" * 50)
        return []

    for sira, islem in enumerate(gecmis, start=1):
        print(f"\nİŞLEM NO       : {sira}")
        print(f"İŞLEM ADI      : {islem.get('islem_adi', 'Bilinmiyor')}")
        print(f"TARİH          : {islem.get('tarih', 'Bilinmiyor')}")
        print(f"KULLANILAN MATRİSLER: {islem.get('matrisler', [])}")
        print(f"SONUÇ          : {islem.get('sonuc', 'Bilinmiyor')}")
        print("-" * 50)

    print(f"Toplam işlem sayısı: {len(gecmis)}")
    print("=" * 50)

    return gecmis


def gecmisi_temizle(dosya_adi=GECMIS_DOSYASI):
    """
    Kaydedilmiş işlem geçmişini temizler.
    JSON dosyasının içeriğini boş liste olarak günceller.
    """
    try:
        with open(dosya_adi, "w", encoding="utf-8") as dosya:
            json.dump([], dosya, ensure_ascii=False, indent=4)

        print("İşlem geçmişi başarıyla temizlendi.")
        return True

    except OSError as hata:
        print(f"İşlem geçmişi temizlenemedi: {hata}")
        return False


def islem_sayisini_getir(dosya_adi=GECMIS_DOSYASI):
    """Kaydedilmiş toplam işlem sayısını döndürür."""
    gecmis = gecmisi_yukle(dosya_adi)
    return len(gecmis)
