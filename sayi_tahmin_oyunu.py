gizli_sayi = 50
hak = 10
while hak > 0:
    tahmin = int(input("Bir sayı tahmin edin (1-100): "))
    if tahmin == gizli_sayi:
        print("Tebrikler! Doğru tahmin ettiniz.")
        break
    if tahmin < gizli_sayi:
        hak -= 1
        print(f"Daha büyük bir sayı tahmin edin.{hak} hakkınız kaldı.")
    elif tahmin > gizli_sayi:
        hak -= 1
        print(f"Daha küçük bir sayı tahmin edin.{hak} hakkınız kaldı.")