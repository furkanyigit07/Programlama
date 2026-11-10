while True:
    girilen_tur = input("sınıf türünü giriniz: ")
    for sinif in siniflar:
        if girilen_tur == sinif["tur"]:
            print((f"Sınıf Adı: {sinif['ad']}, Sınıf Kodu: {sinif['kod']}"))