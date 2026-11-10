toplam_kayit = 47
sayfa_basina_kayit = 10
sayfa_sayisi = toplam_kayit // sayfa_basina_kayit
if toplam_kayit % sayfa_basina_kayit != 0:
    sayfa_sayisi += 1
print(f"Toplam sayfa sayısı: {sayfa_sayisi}")
son_sayfadaki_kayit = toplam_kayit % sayfa_basina_kayit
if son_sayfadaki_kayit == 0:
    son_sayfadaki_kayit = sayfa_basina_kayit
print(f"Son sayfada gösterilecek kayıt sayısı: {son_sayfadaki_kayit}")