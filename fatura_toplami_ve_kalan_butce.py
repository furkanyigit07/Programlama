from girdi_araclari import tutar_al

faturalar = []
butce = tutar_al("Şu anki bütçenizi giriniz: ")
for ad in ("Doğalgaz", "Elektrik", "Su", "İnternet"):
    tutar = tutar_al(f"{ad} faturasının tutarını giriniz: ")
    faturalar.append({"ad": ad, "tutar": tutar})

toplam = sum(fatura["tutar"] for fatura in faturalar)
kalan_butce = butce - toplam
print(f"Fatura toplamı: {toplam:.2f} TL")
print(f"Kalan bütçe: {kalan_butce:.2f} TL")
