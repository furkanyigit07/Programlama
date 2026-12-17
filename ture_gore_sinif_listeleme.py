from sinif_verileri import siniflar

tur = input("Sınıf türünü giriniz (bilgisayar/normal): ").strip().lower()
bulundu = False
for sinif in siniflar:
    if tur == sinif["tur"]:
        print(f"Sınıf Adı: {sinif['ad']}, Sınıf Kodu: {sinif['kod']}")
        bulundu = True
if not bulundu:
    print("Bu türde sınıf bulunamadı.")
