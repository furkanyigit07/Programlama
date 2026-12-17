from girdi_araclari import metin_al, tam_sayi_al

kullanici_sayisi = tam_sayi_al("Kaç kullanıcı ekleyeceksiniz? ", en_az=0)
kullanicilar = []

for i in range(kullanici_sayisi):
    kullanici_adi = metin_al(f"{i + 1}. kullanıcı adını giriniz: ")
    kullanicilar.append(kullanici_adi)

print("Girilen kullanıcılar:", kullanicilar)
