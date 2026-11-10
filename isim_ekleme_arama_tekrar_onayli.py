isimler = ["Ahmet", "Mehmet", "Ayşe", "Fatma", "Ali", "Veli", "Zeynep", "Elif", "Murat", "Hüseyin"]
print("Yapabileceğiniz işlemler: 1. İsim ekleme 2. İsim arama")
islem_secimi = input("Lütfen yapmak istediğiniz işlemi seçiniz (1 veya 2): ")
if islem_secimi == "1":
    eklenecek_isim = input("Lütfen eklemek istediğiniz ismi giriniz: ")
    if eklenecek_isim not in isimler:
        isimler.append(eklenecek_isim)
        print(f"{eklenecek_isim} listeye eklendi.")
    else:
        tekrar_ekleme_cevabi = input(
            "Bu isim eklenmiştir, tekrar eklemek ister misiniz? (Evet/Hayır): "
        )
        if tekrar_ekleme_cevabi.strip().casefold() == "evet":
            isimler.append(eklenecek_isim)
elif islem_secimi == "2":
    aranacak_isim = input("Lütfen aramak istediğiniz ismi giriniz: ")
    if aranacak_isim in isimler:
        print(f"{aranacak_isim} listede bulundu.")
    else:
        print(f"{aranacak_isim} listede bulunamadı.")
