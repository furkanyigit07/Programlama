#kullanıcıya kaçtane kullanıcı girmek istediğini sor kullanıcının girdiği sayı kadar kullanıcıdan kullanıcı adı al almış olduğun verileri kullanıcılar adındaki diziye ekllencek 
kullanici_sayisi = int (input("Kaç tane kullanıcı girmek istiyorsun :"))
kullanicilar = []
for i in range (kullanici_sayisi):
    kullanici_adi = input(f"{i+1}. kullanıcı adını giriniz: ")
    kullanicilar.append(kullanici_adi)
print("Girilen kullanıcılar:", kullanicilar)

