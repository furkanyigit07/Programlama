#Bir kullanıcı kayıt formu oluşacak formda kullanıcı adı Şifre Şifre Tekrarı mail ve telefon numarısı sormaktadır kullanıcıların girmiş olduğu verileri sözluk oluşturarak tutunuz tüm kullanıcıları bir dizide toplayınız Kaç kullanıcı kaydı olacağını kullanıcıya sor
kullanici_listesi=[]
kayit_sayisi=int(input("Kaç kullanıcı kaydı yapılacak? :"))
for i in range(kayit_sayisi):
    kullanici_adi=input("Kullanıcı adını giriniz: ")
    sifre=input("Şifreyi giriniz: ")
    sifre_tekrar=input("Şifreyi tekrar giriniz: ")
    while sifre != sifre_tekrar:
        print("Şifreler eşleşmiyor. Tekrar giriniz.")
        sifre=input("Şifreyi giriniz: ")
        sifre_tekrar=input("Şifreyi tekrar giriniz: ")
    mail=input("Mail adresinizi giriniz: ")
    telefon_numarasi=input("Telefon numaranızı giriniz: ")

    kullanici_bilgileri={
        "Kullanıcı Adı": kullanici_adi,
        "Şifre": sifre,
        "Mail": mail,
        "Telefon Numarası": telefon_numarasi
    }

    kullanici_listesi.append(kullanici_bilgileri)
