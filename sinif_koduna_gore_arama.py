from sinif_verileri import siniflar

kod = input("Sınıf kodunu giriniz: ").strip().upper()
for sinif in siniflar:
    if kod == sinif["kod"]:
        print(f"Sınıf Adı: {sinif['ad']}, Türü: {sinif['tur']}")
        break
else:
    print("Sınıf kodu bulunamadı.")
