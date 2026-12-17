from decimal import Decimal

from girdi_araclari import tutar_al


def indirimli_fiyat_hesapla(fiyat):
    if fiyat > 1000:
        return fiyat * Decimal("0.80")
    if fiyat > 500:
        return fiyat * Decimal("0.90")
    return fiyat


if __name__ == "__main__":
    fiyat = tutar_al("Ürün fiyatını giriniz: ")
    indirimli_fiyat = indirimli_fiyat_hesapla(fiyat)
    if indirimli_fiyat == fiyat:
        print("İndirim uygulanamaz.")
    print(f"Ödenecek fiyat: {indirimli_fiyat:.2f} TL")
