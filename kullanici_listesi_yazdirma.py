# kullanıcılar dizisi oluşturuluyor oluşan dizi kullanıcı adı şifre ve email bilgilerini tutacak sözlük oluştur sözküğe en az bir veri girerek ekranda yazdırınız.
#tüm elemanları döngüyle ekrana yazdırınız.
kullanicilar = [{"kullanıcı_adı": "furkan123", "şifre": "12345", "eposta": "ornek1@example.com"}, {"kullanıcı_adı": "yigit123", "şifre": "54321", "eposta": "ornek2@example.com"}]
for kullanici in kullanicilar:
    print("Kullanıcı Adı:", kullanici["kullanıcı_adı"])
    print("Şifre:", "********")
    print("E-posta:", kullanici["eposta"])
