from girdi_araclari import metin_al, tam_sayi_al

sinavlar = []
sinav_sayisi = tam_sayi_al("Kaç sınav gireceksiniz? ", en_az=0)
for _ in range(sinav_sayisi):
    sinav = {
        "ders_kodu": metin_al("Ders kodu: "),
        "ders_adi": metin_al("Ders adı: "),
        "sınav_tarihi": metin_al("Sınav tarihi: "),
        "ogrenci_sayisi": tam_sayi_al("Öğrenci sayısı: ", en_az=0),
    }
    sinavlar.append(sinav)
print("Girilen sınavlar:", sinavlar)
