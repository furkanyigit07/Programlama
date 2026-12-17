from random import randint

from girdi_araclari import tam_sayi_al


def oyun(gizli_sayi, hak=10):
    while hak > 0:
        tahmin = tam_sayi_al("Bir sayı tahmin edin (1-100): ", en_az=1, en_cok=100)
        if tahmin == gizli_sayi:
            print("Tebrikler! Doğru tahmin ettiniz.")
            return True
        hak -= 1
        if tahmin < gizli_sayi:
            print(f"Daha büyük bir sayı tahmin edin. {hak} hakkınız kaldı.")
        else:
            print(f"Daha küçük bir sayı tahmin edin. {hak} hakkınız kaldı.")

    print(f"Tahmin hakkınız bitti. Gizli sayı: {gizli_sayi}")
    return False


if __name__ == "__main__":
    oyun(randint(1, 100))
