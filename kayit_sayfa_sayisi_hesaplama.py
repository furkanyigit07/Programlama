def sayfalama(toplam_kayit, sayfa_basina_kayit):
    if toplam_kayit < 0 or sayfa_basina_kayit <= 0:
        raise ValueError("Kayıt sayısı negatif, sayfa kapasitesi sıfır veya negatif olamaz.")
    sayfa_sayisi, kalan = divmod(toplam_kayit, sayfa_basina_kayit)
    if kalan:
        sayfa_sayisi += 1
    son_sayfadaki_kayit = kalan or (sayfa_basina_kayit if toplam_kayit else 0)
    return sayfa_sayisi, son_sayfadaki_kayit


if __name__ == "__main__":
    sayfa_sayisi, son_sayfadaki_kayit = sayfalama(47, 10)
    print(f"Toplam sayfa sayısı: {sayfa_sayisi}")
    print(f"Son sayfada gösterilecek kayıt sayısı: {son_sayfadaki_kayit}")
