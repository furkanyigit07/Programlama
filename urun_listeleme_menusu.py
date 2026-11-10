print("1- Ürünleri listele")
print("2- Çıkış")
secim = int(input("Seçiminizi yapınız:"))
if secim == 1:
    for urun in urunler.values():
        print(urun["ad"], ";)", urun["fiyat"], "TL")
elif secim == 2:
    print("güle güle kullanıcı")