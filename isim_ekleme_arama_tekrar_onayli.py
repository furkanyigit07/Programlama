from girdi_araclari import metin_al

isimler = ["Ahmet", "Mehmet", "Ayşe", "Fatma", "Ali", "Veli", "Zeynep", "Elif", "Murat", "Hüseyin"]

print("1. İsim ekleme\n2. İsim arama")
islem = input("İşlem seçiniz: ").strip()
if islem in ("1", "2"):
    isim = metin_al("İsim giriniz: ")
    bulundu = any(kayit.casefold() == isim.casefold() for kayit in isimler)
    if islem == "1":
        if bulundu:
            cevap = input("Bu isim mevcut. Tekrar eklensin mi? (Evet/Hayır): ").strip().casefold()
            if cevap != "evet":
                print("Ekleme iptal edildi.")
            else:
                isimler.append(isim)
                print(f"{isim} listeye tekrar eklendi.")
        else:
            isimler.append(isim)
            print(f"{isim} listeye eklendi.")
    elif bulundu:
        print(f"{isim} listede bulundu.")
    else:
        print(f"{isim} listede bulunamadı.")
else:
    print("Geçersiz işlem.")
