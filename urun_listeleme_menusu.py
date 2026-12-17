from urun_verileri import urunler

print("1- Ürünleri listele")
print("2- Çıkış")
secim = input("Seçiminizi yapınız: ").strip()
if secim == "1":
    for kod, urun in urunler.items():
        print(f"{kod} - {urun['ad']}: {urun['fiyat']:.2f} TL")
elif secim == "2":
    print("Güle güle!")
else:
    print("Geçersiz seçim.")
