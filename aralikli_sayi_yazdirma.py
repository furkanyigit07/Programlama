while True:
    try:
        baslangic = int(input("Başlangıç sayısını giriniz: "))
        bitis = int(input("Bitiş sayısını giriniz: "))
        artis = int(input("Artış miktarını giriniz: "))
    except ValueError:
        print("Lütfen tam sayı giriniz.")
        continue

    if baslangic < bitis and artis > 0:
        break
    print("Başlangıç değeri bitiş değerinden küçük ve artış miktarı pozitif olmalıdır.")

for sayi in range(baslangic, bitis, artis):
    print(sayi)
