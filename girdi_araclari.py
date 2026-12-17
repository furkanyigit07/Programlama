"""Konsol alıştırmalarında kullanılan basit girdi doğrulama araçları."""

from decimal import Decimal, InvalidOperation


def tam_sayi_al(mesaj, en_az=None, en_cok=None):
    while True:
        try:
            sayi = int(input(mesaj))
            if (en_az is None or sayi >= en_az) and (en_cok is None or sayi <= en_cok):
                return sayi
        except ValueError:
            pass
        print("Geçersiz sayı. Lütfen istenen aralıkta bir tam sayı giriniz.")


def metin_al(mesaj):
    while True:
        metin = input(mesaj).strip()
        if metin:
            return metin
        print("Bu alan boş bırakılamaz.")


def tutar_al(mesaj):
    while True:
        try:
            tutar = Decimal(input(mesaj).strip().replace(",", "."))
            if tutar.is_finite() and tutar >= 0:
                return tutar
        except InvalidOperation:
            pass
        print("Lütfen sıfır veya pozitif bir tutar giriniz.")
