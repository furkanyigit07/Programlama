from sinif_verileri import siniflar

saat = input("Saatinizi giriniz (09:00–17:00): ").strip()
bulundu = False
for sinif in siniflar:
    if sinif["saatler"].get(saat) == "dolu":
        print(f"{sinif['kod']} - {sinif['ad']} sınıfı {saat} saatinde dolu")
        bulundu = True
if not bulundu:
    print("Girilen saat için dolu sınıf bulunamadı.")
