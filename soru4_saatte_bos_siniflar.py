while True:
    kullanici_saat = input("saatinizi giriniz ")
    for sinif in siniflar:
        if kullanici_saat in sinif["saatler"] and sinif["saatler"][kullanici_saat] == "boş":
            print(f"{sinif['ad']} sınıfı {kullanici_saat} saatinde boş")
    else:
        print("Girilen saat için boş sınıf bulunamadı")
