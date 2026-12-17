from girdi_araclari import tam_sayi_al

ogrenci_sayisi = tam_sayi_al("Kaç öğrencinin numarasını gireceksiniz? ", en_az=0)
ogrenci_numaralari = []

for i in range(ogrenci_sayisi):
    numara = tam_sayi_al(f"{i + 1}. öğrenci numarasını giriniz: ", en_az=0)
    ogrenci_numaralari.append(numara)

print("Eklenen öğrenci numaraları:", ogrenci_numaralari)
if ogrenci_numaralari:
    ortalama = sum(ogrenci_numaralari) / len(ogrenci_numaralari)
    print(f"Öğrenci numaralarının ortalaması: {ortalama:.2f}")
else:
    print("Ortalama hesaplamak için en az bir numara gerekir.")
