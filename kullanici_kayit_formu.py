from getpass import getpass

from girdi_araclari import metin_al, tam_sayi_al

kullanici_listesi = []
kayit_sayisi = tam_sayi_al("Kaç kullanıcı kaydı yapılacak? ", en_az=0)

for _ in range(kayit_sayisi):
    kullanici_adi = metin_al("Kullanıcı adını giriniz: ")
    while True:
        sifre = getpass("Şifreyi giriniz: ")
        sifre_tekrar = getpass("Şifreyi tekrar giriniz: ")
        if sifre and sifre == sifre_tekrar:
            break
        print("Şifreler eşleşmiyor veya boş. Tekrar giriniz.")

    # Bu form yalnızca kayıt alıştırmasıdır; şifreler listede tutulmaz.
    kullanici_listesi.append({
        "Kullanıcı Adı": kullanici_adi,
        "E-posta": metin_al("E-posta adresinizi giriniz: "),
        "Telefon Numarası": metin_al("Telefon numaranızı giriniz: "),
    })

print(f"{len(kullanici_listesi)} kullanıcı kaydı alındı.")
