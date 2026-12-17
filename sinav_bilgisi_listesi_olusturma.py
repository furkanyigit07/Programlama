#kullanıcıdan kaç tane sınav bilgisi gireceğini sor kullanıcının girdiği sayı kadar kullanıcıdan dersin kodu dersin adı sınav tarihi öğrenci sayısı bilgisini al sınaclar diye oluşan dizinin içine sözlük olarak ekliceksin
sinavlar = []
sinav_sayisi =int(input("kaç tane sınav girecesiniz:"))
for i in range (sinav_sayisi):
    ders_kodu = input("ders kodu:")
    ders_adi = input("ders adı:")
    sinav_tarihi = input("sınav tarihi:")
    ogrenci_sayisi = int(input("öğrenci sayısı:"))
    sinav = {
        "ders_kodu": ders_kodu,
        "ders_adi": ders_adi,
        "sınav_tarihi": sinav_tarihi,
        "ogrenci_sayisi": ogrenci_sayisi,
    }
    sinavlar.append(sinav)
print("Girilen sınavlar:", sinavlar)
