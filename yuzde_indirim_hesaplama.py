fiyat = int(input("Bir sayi giriniz: "))
indirim_orani = 10
buyuk_indirim_orani = 20
yuzde = 100
if fiyat > 1000:
    indirimli_fiyat = fiyat - (fiyat * buyuk_indirim_orani / yuzde)
    print(f"İndirimli fiyat: {indirimli_fiyat}")
elif fiyat > 500:
    indirimli_fiyat = fiyat - (fiyat * indirim_orani / yuzde)
    print(f"İndirimli fiyat: {indirimli_fiyat}")
else:
    print("İndirim uygulanamaz")


