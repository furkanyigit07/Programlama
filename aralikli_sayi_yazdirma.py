baslangic = int(input("Başlangıç sayısını giriniz: "))
bitis = int(input("Bitiş sayısını giriniz: "))
artis = int(input("Artış miktarını giriniz: "))
while baslangic >= bitis:
    print("Başlangıç değeri bitiş değerinden küçük ve artış miktarı pozitif olmalıdır.")
    baslangic = int(input("Başlangıç sayısını giriniz: "))
    bitis = int(input("Bitiş sayısını giriniz: "))
    artis = int(input("Artış miktarını giriniz: "))
if baslangic < bitis:
    for sayi in range(baslangic, bitis, artis):
        print(sayi)
else:
    print("Başlangıç değeri bitiş değerinden küçük ve artış miktarı pozitif olmalıdır.")