from sinif_verileri import siniflar

saat = input("Saatinizi giriniz (09:00–17:00): ").strip()
bulundu = False
for sinif in siniflar:
    if sinif["saatler"].get(saat) == "boş":
        print(f"{sinif['kod']} - {sinif['ad']} sınıfı {saat} saatinde boş")
        bulundu = True
if not bulundu:
    print("Girilen saat için boş sınıf bulunamadı.")
