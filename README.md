# Programlama

Python öğrenirken geliştirilen konsol uygulamaları ve algoritma alıştırmaları.

## İçerik

| Konu | Örnek |
| --- | --- |
| Döngüler | [Aralıklı sayı yazdırma](aralikli_sayi_yazdirma.py), [Sayı tahmin oyunu](sayi_tahmin_oyunu.py) |
| Listeler ve sözlükler | [İsim arama](isim_ekleme_arama.py), [Sınav bilgileri](sinav_bilgisi_listesi_olusturma.py) |
| Bütçe | [Fatura toplamı](fatura_toplami_ve_kalan_butce.py), [İndirim hesaplama](yuzde_indirim_hesaplama.py) |
| Ürün işlemleri | [Ürün listeleme](urun_listeleme_menusu.py), [Ürün sepeti](urun_sepeti.py) |
| Sınıf sorguları | [Kodla arama](sinif_koduna_gore_arama.py), [Boş sınıflar](saatte_bos_siniflar.py), [Vize soruları](vize_calisma_sorulari.md) |

## Çalıştırma

Python 3 yeterlidir; harici paket gerekmez.

```bash
python3 urun_sepeti.py
python3 saatte_bos_siniflar.py
```

Ortak veri dosyaları: `sinif_verileri.py` ve `urun_verileri.py`. Girdi doğrulama yardımcıları `girdi_araclari.py` dosyasındadır.

## Testler

```bash
python3 -m unittest discover -s testler -v
```

Kullanıcı ve ödeme örnekleri eğitim amaçlıdır; gerçek şifreler veya hesap bilgileriyle kullanılmamalıdır. Kayıt formu şifreleri saklamaz.
