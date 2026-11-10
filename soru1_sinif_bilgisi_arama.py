from sinif_verileri import siniflar
while True:
    kullanici_kod = input("kodunuzu giriniz")
    for sinif in siniflar:
        if kullanici_kod == sinif["kod"]:
            print(sinif["ad"])
            break
    else:
        print("kod bulunamadı")
        break