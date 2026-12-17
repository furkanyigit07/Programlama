from getpass import getpass

# kullanıcılar dizisi oluştur kullanıcılar diisinin icinde sözlük oluştur sözlüğün key değeri aktiflik dururmu örnek 3 tane veri girilecek kullanıcıdan kullanıcı adı şifre al girilen kullanıcı adı dizi elemanında mevcutsa hoşgeldin kullanıcı sözlükdeki aktif değeri true ye çevireceksin
kullanicilar = [
    {"kullanıcı_adı": "furkan", "şifre": "1234", "aktif": False},
    {"kullanıcı_adı": "ahmet", "şifre": "5678", "aktif": False},
    {"kullanıcı_adı": "ayşe", "şifre": "abcd", "aktif": False}
]
kullanici_adi = input("Kullanıcı adınızı giriniz: ")
sifre = getpass("Şifrenizi giriniz: ")
for kullanici in kullanicilar:
    if kullanici_adi == kullanici["kullanıcı_adı"] and sifre == kullanici["şifre"]:
        print(f"hoşgeldiniz {kullanici_adi}")
        kullanici["aktif"] = True
        break
else:
    print("Kullanıcı adı veya şifre yanlış")
