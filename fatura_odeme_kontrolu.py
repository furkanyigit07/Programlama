from girdi_araclari import tutar_al

# Eğitim amaçlı örnek fatura ve hesap numaraları.
sabit_fatura_numarasi = "frkn123456"
sabit_hesap_numarasi = "1234567890"
fatura_tutari = 1500

while input("Fatura numarasını girin: ").strip() != sabit_fatura_numarasi:
    print("Fatura numarası hatalı. Lütfen tekrar deneyin.")

while input("Ödeme yapılacak hesap numarasını girin: ").strip() != sabit_hesap_numarasi:
    print("Hesap numarası hatalı. Lütfen tekrar deneyin.")

while True:
    odeme_tutari = tutar_al("Ödemek istediğiniz tutarı girin: ")
    if odeme_tutari == fatura_tutari:
        print("Ödeme tamamlandı (eğitim amaçlı simülasyon).")
        break
    print(f"Fatura tutarı {fatura_tutari} TL'dir. Lütfen doğru tutarı girin.")
