from sinif_verileri import siniflar

bulundu = False
for sinif in siniflar:
    tamamen_bos = bool(sinif["saatler"])
    for durum in sinif["saatler"].values():
        if durum != "boş":
            tamamen_bos = False
            break
    if tamamen_bos:
        print(sinif["kod"])
        bulundu = True

if not bulundu:
    print("Tamamen boş sınıf bulunamadı.")
