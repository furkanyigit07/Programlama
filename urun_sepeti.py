
urunler = {
    1:  {"ad": "Elma (1 kg)",       "fiyat": 35.0},
    2:  {"ad": "Muz (1 kg)",        "fiyat": 60.0},
    3:  {"ad": "Süt (1 L)",         "fiyat": 32.5},
    4:  {"ad": "Ekmek",             "fiyat": 15.0},
    5:  {"ad": "Yumurta (10'lu)",   "fiyat": 55.0},
    6:  {"ad": "Peynir (500 g)",    "fiyat": 120.0},
    7:  {"ad": "Zeytin (500 g)",    "fiyat": 95.0},
    8:  {"ad": "Domates (1 kg)",    "fiyat": 30.0},
    9:  {"ad": "Salatalık (1 kg)",  "fiyat": 25.0},
    10: {"ad": "Pirinç (1 kg)",     "fiyat": 70.0},
    11: {"ad": "Makarna",           "fiyat": 20.0},
    12: {"ad": "Un (2 kg)",         "fiyat": 65.0},
    13: {"ad": "Şeker (1 kg)",      "fiyat": 45.0},
    14: {"ad": "Çay (1 kg)",       "fiyat": 210.0},
    15: {"ad": "Kahve (100 g)",     "fiyat": 150.0},
    16: {"ad": "Su (5 L)",          "fiyat": 25.0},
    17: {"ad": "Meyve Suyu (1 L)",  "fiyat": 40.0},
    18: {"ad": "Çikolata",          "fiyat": 30.0},
    19: {"ad": "Bisküvi",           "fiyat": 18.0},
    20: {"ad": "Deterjan (3 kg)",   "fiyat": 250.0}
}
sepet = []
print("1- Tekli ürün ekleme")
print("2- Çoklu ürün ekleme")
secim = int(input("Seçiminizi yapınız: "))
if secim == 1:
    urun_kod = int(input("Ürün kodunu giriniz: "))
    if urun_kod in urunler:
        sepet.append(urunler[urun_kod])
        print("Ürün sepete eklendi")
    else:
        print("Kodu kontrol ediniz. Ürün bulunamad")
elif secim == 2:
    urun_kod = input("Ürün kodunu giriniz (Çıkış q): ")
    while urun_kod != "q":
        urun_kod = int(urun_kod)
        if urun_kod in urunler:
            sepet.append(urunler[urun_kod])
            print("Ürün sepete eklendi")
        else:
            print("Ürün bulunamadı")
        urun_kod = input("Ürün kodunu giriniz (Çıkış q): ")
toplam = 0
print("Sepetteki ürünler:")
for urun in sepet:
    print(urun["ad"], ";)", urun["fiyat"], "TL")
    toplam = toplam + urun["fiyat"]
print("Sepet tutarı:", toplam, "TL")


