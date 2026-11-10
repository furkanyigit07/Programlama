# kullanıcılar dizisi oluşturuluyor oluşan dizi kullanıcı adı şifre ve email bilgilerini tutacak sözlük oluştur sözküğe en az bir veri girerek ekranda yazdırınız.
#tüm elemanları döngüyle ekrana yazdırınız.
kullanicilar = [{"kullanıcı_adı": "furkan123", "şifre": "12345", "gmail": "yigitfurkan474@gmail.com"}, {"kullanıcı_adı": "yigit123", "şifre": "54321", "gmail": "yigitfurkan5234@gmail.com"}]
for kullanici in kullanicilar:
    print("Kullanıcı Adı:", kullanici["kullanıcı_adı"])
    print("Şifre:", kullanici["şifre"])
    print("Gmail:", kullanici["gmail"])