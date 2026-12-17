from sinif_verileri import siniflar

bilgisayar_lab=0
normal_lab=0
for sinif in siniflar:
    if sinif["tur"]=="bilgisayar":
        bilgisayar_lab+=1
    elif sinif["tur"]=="normal":
        normal_lab+=1
print(f"Bilgisayar laboratuvarı sayısı: {bilgisayar_lab}")
print(f"Normal derslik sayısı: {normal_lab}")