from girdi_araclari import tam_sayi_al

sayilar = []
sayi_adedi = tam_sayi_al("Kaç sayı gireceksiniz? ", en_az=0)
for i in range(sayi_adedi):
    sayi = tam_sayi_al(f"{i + 1}. sayıyı giriniz: ")
    sayilar.append(sayi)

print("Girilen sayılar:", sayilar)
