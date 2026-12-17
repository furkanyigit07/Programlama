# Programlama

Python öğrenirken yazdığım küçük konsol uygulamaları ve algoritma alıştırmaları.

## İçerik

| Konu | Örnek dosya |
| --- | --- |
| Döngüler ve sayı işlemleri | `aralikli_sayi_yazdirma.py`, `sayi_tahmin_oyunu.py` |
| Liste ve sözlükler | `isim_ekleme_arama.py`, `sinav_bilgisi_listesi_olusturma.py` |
| Fatura ve bütçe | `fatura_toplami_ve_kalan_butce.py` |
| Ürün listeleme ve sepet | `urun_listeleme_menusu.py`, `urun_sepeti.py` |
| Sınıf ve saat sorguları | `soru1_sinif_bilgisi_arama.py`–`soru5_saatte_dolu_siniflar.py` |

## Çalıştırma

Python 3 kurulu olması yeterlidir; harici paket gerekmez.

```bash
python3 urun_sepeti.py
python3 soru4_saatte_bos_siniflar.py
```

Sınıf örnekleri `sinif_verileri.py`, ürün örnekleri ise `urun_verileri.py` içindeki ortak verileri kullanır.

## Testler

```bash
python3 -m unittest discover -s tests -v
```

Giriş ve kayıt örnekleri eğitim amaçlıdır. Gerçek kullanıcı bilgileri veya şifreler ile kullanılmamalıdır.
