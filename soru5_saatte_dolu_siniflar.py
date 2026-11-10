while True:
    kullanici_saat = input("saatinizi giriniz ")
    for sinif in siniflar:
        if kullanici_saat in sinif["saatler"] and sinif["saatler"][kullanici_saat] == "dolu":
            print(f"{sinif['ad']} sınıfı {kullanici_saat} saatinde dolu")
    else:
        print("Girilen saat için dolu sınıf bulunamadı")