# kullanıcılar dizisi oluşturuluyor oluşan dizi kullanıcı adı şifre ve email bilgilerini tutacak sözlük oluştur sözküğe en az bir veri girerek ekranda yazdırınız.
kullanicilar = []
kullanici = {"kullanıcı_adı": "furkan123", "şifre": "12345", "gmail": "yigitfurkan474@gmail.com"}
kullanicilar.append(kullanici)
girilen_veri = kullanicilar[0]
for kullanici in kullanicilar:
    print("Kullanıcı Adı:", kullanici["kullanıcı_adı"])
    print("Şifre:", kullanici["şifre"])
    print("Gmail:", kullanici["gmail"])