isimler = ["", "", "", ""]
while True:
    try:
        kisi_sayisi = int(input(f"Kaç kişi eklemek istiyorsunuz (0-{len(isimler)}): "))
        if 0 <= kisi_sayisi <= len(isimler):
            break
    except ValueError:
        pass
    print("Lütfen liste kapasitesine uygun bir sayı giriniz.")

for i in range(kisi_sayisi):
    isimler[i] = input("İsim giriniz: ").strip()

eklenen_isimler = [isim for isim in isimler if isim]
print("Eklenen isimler:", eklenen_isimler)
