# Vize çalışma soruları

Tüm sınıf alıştırmalarında `sinif_verileri.py` içindeki ortak veri listesi kullanılır.

| Soru | Görev | İlgili dosya |
| --- | --- | --- |
| 1 | Kodla sınıfın adını ve türünü bulma | [Çözüm](sinif_koduna_gore_arama.py) |
| 2 | Türe göre sınıfların kodunu ve adını listeleme | [Çözüm](ture_gore_sinif_listeleme.py) |
| 3 | Laboratuvar ve normal derslik sayısını ayrı hesaplama | [Çözüm](sinif_turlerinin_sayisi.py) |
| 4 | Belirli saatte boş sınıfları bulma | [Çözüm](saatte_bos_siniflar.py) |
| 5 | Belirli saatte dolu sınıfları bulma | [Çözüm](saatte_dolu_siniflar.py) |
| 6 | Kodla seçilen sınıfın boş saatlerini bulma | Aşağıdaki örnek |
| 7 | Kodla seçilen sınıfın dolu saatlerini bulma | Aşağıdaki örnek |
| 8 | Bilgisayar laboratuvarlarının boş saatlerini listeleme | Aşağıdaki örnek |
| 9 | Belirli tür ve saatte boş sınıfları arama | Aşağıdaki örnek |
| 10 | İki belirtilen saatte de dolu olan sınıfları bulma | Aşağıdaki örnek |
| 11 | Tamamen dolu sınıfları bulma | Aşağıdaki örnek |
| 12 | Tamamen boş sınıfları bulma | [Çözüm](tamamen_bos_siniflar.py) |

## 6–7. Sınıfın boş veya dolu saatleri

```python
from sinif_verileri import siniflar

kod = input("Sınıf kodu: ").strip().upper()
aranan_durum = input("Durum (boş/dolu): ").strip().lower()

for sinif in siniflar:
    if sinif["kod"] == kod:
        for saat, durum in sinif["saatler"].items():
            if durum == aranan_durum:
                print(saat)
        break
else:
    print("Sınıf bulunamadı.")
```

## 8. Laboratuvarların boş saatleri

```python
from sinif_verileri import siniflar

for sinif in siniflar:
    if sinif["tur"] == "bilgisayar":
        for saat, durum in sinif["saatler"].items():
            if durum == "boş":
                print(sinif["kod"], saat)
```

## 9. Türe ve saate göre boş sınıflar

```python
from sinif_verileri import siniflar

tur = input("Sınıf türü: ").strip().lower()
saat = input("Saat: ").strip()
for sinif in siniflar:
    if sinif["tur"] == tur and sinif["saatler"].get(saat) == "boş":
        print(sinif["kod"])
```

## 10. İki saatte de dolu sınıflar

```python
from sinif_verileri import siniflar

ilk = input("İlk saat: ").strip()
ikinci = input("İkinci saat: ").strip()
for sinif in siniflar:
    if sinif["saatler"].get(ilk) == "dolu" and sinif["saatler"].get(ikinci) == "dolu":
        print(sinif["kod"])
```

## 11. Tamamen dolu sınıflar

```python
from sinif_verileri import siniflar

for sinif in siniflar:
    saatler = sinif["saatler"]
    if saatler and all(durum == "dolu" for durum in saatler.values()):
        print(sinif["kod"])
```
