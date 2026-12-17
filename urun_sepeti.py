from urun_verileri import urunler

sepet = []


def urun_ekle(kod):
    try:
        urun_kod = int(kod)
    except ValueError:
        print("Geçersiz ürün kodu.")
        return
    if urun_kod in urunler:
        sepet.append(urunler[urun_kod])
        print("Ürün sepete eklendi.")
    else:
        print("Ürün bulunamadı.")


print("1- Tekli ürün ekleme")
print("2- Çoklu ürün ekleme")
secim = input("Seçiminizi yapınız: ").strip()
if secim == "1":
    urun_ekle(input("Ürün kodunu giriniz: "))
elif secim == "2":
    while True:
        kod = input("Ürün kodunu giriniz (Çıkış q): ").strip()
        if kod.lower() == "q":
            break
        urun_ekle(kod)
else:
    print("Geçersiz seçim.")

toplam = 0
print("Sepetteki ürünler:")
for urun in sepet:
    print(f"{urun['ad']}: {urun['fiyat']:.2f} TL")
    toplam += urun["fiyat"]
print(f"Sepet tutarı: {toplam:.2f} TL")
