import contextlib
import io
import runpy
import subprocess
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def calistir(dosya, *girdiler):
    sonuc = subprocess.run(
        [sys.executable, str(ROOT / dosya)],
        input="\n".join(girdiler) + "\n",
        text=True,
        encoding="utf-8",
        capture_output=True,
        timeout=5,
        check=True,
    )
    return sonuc.stdout


class SinifTestleri(unittest.TestCase):
    def test_kod_ve_tur(self):
        cikti = calistir("soru1_sinif_bilgisi_arama.py", "b101")
        self.assertIn("Bilgisayar Laboratuvarı 1", cikti)
        self.assertIn("Türü: bilgisayar", cikti)
        self.assertIn("bulunamadı", calistir("soru1_sinif_bilgisi_arama.py", "X100"))

    def test_ture_gore_listeleme(self):
        cikti = calistir("soru2_ture_gore_sinif_listeleme.py", "normal")
        self.assertIn("D101", cikti)
        self.assertIn("D105", cikti)
        self.assertNotIn("B101", cikti)

    def test_sinif_sayilari(self):
        cikti = calistir("soru3_sinif_sayilari.py")
        self.assertIn("Bilgisayar laboratuvarı sayısı: 5", cikti)
        self.assertIn("Normal derslik sayısı: 5", cikti)

    def test_bos_siniflar(self):
        cikti = calistir("soru4_saatte_bos_siniflar.py", "09:00")
        self.assertIn("B102", cikti)
        self.assertNotIn("B101", cikti)
        self.assertNotIn("bulunamadı", cikti)
        self.assertIn("bulunamadı", calistir("soru4_saatte_bos_siniflar.py", "22:00"))

    def test_dolu_siniflar(self):
        cikti = calistir("soru5_saatte_dolu_siniflar.py", "09:00")
        self.assertIn("B101", cikti)
        self.assertNotIn("B102", cikti)
        self.assertNotIn("bulunamadı", cikti)

    def test_saate_ve_ture_gore(self):
        cikti = calistir("saat_ve_ture_gore_dolu_siniflar.py", "09:00", "bilgisayar")
        self.assertIn("B101", cikti)
        self.assertNotIn("D102", cikti)
        self.assertNotIn("bulunamadı", cikti)

    def test_tamamen_bos_siniflar(self):
        sahte_veri = types.SimpleNamespace(siniflar=[
            {"kod": "KISMI", "saatler": {"09:00": "boş", "10:00": "dolu"}},
            {"kod": "TAM", "saatler": {"09:00": "boş", "10:00": "boş"}},
            {"kod": "VERISIZ", "saatler": {}},
        ])
        cikti = io.StringIO()
        with patch.dict(sys.modules, {"sinif_verileri": sahte_veri}):
            with contextlib.redirect_stdout(cikti):
                runpy.run_path(str(ROOT / "tamamen_bos_siniflar.py"))
        self.assertEqual(cikti.getvalue().strip(), "TAM")

    def test_tamamen_bos_mevcut_veriler(self):
        self.assertIn("bulunamadı", calistir("tamamen_bos_siniflar.py"))


class GirdiTestleri(unittest.TestCase):
    def test_sifir_artis_duzeltilir(self):
        cikti = calistir("aralikli_sayi_yazdirma.py", "1", "5", "0", "1", "5", "2")
        self.assertIn("pozitif", cikti)
        self.assertTrue(cikti.endswith("1\n3\n"))

    def test_negatif_artis_duzeltilir(self):
        cikti = calistir("aralikli_sayi_yazdirma.py", "1", "5", "-1", "2", "5", "2")
        self.assertTrue(cikti.endswith("2\n4\n"))

    def test_butce_sadece_dort_fatura(self):
        cikti = calistir("fatura_toplami_ve_kalan_butce.py", "1000", "100,50", "200", "50", "100")
        self.assertIn("Fatura toplamı: 450.50 TL", cikti)
        self.assertIn("Kalan bütçe: 549.50 TL", cikti)

    def test_gecersiz_tutar(self):
        cikti = calistir("fatura_toplami_ve_kalan_butce.py", "NaN", "100", "-5", "10", "20", "30", "40")
        self.assertIn("pozitif bir tutar", cikti)
        self.assertIn("Fatura toplamı: 100.00 TL", cikti)

    def test_sabit_liste_kapasitesi(self):
        cikti = calistir("sabit_listeye_isim_ekleme.py", "5", "2", "Ada", "Ece")
        self.assertIn("kapasitesine uygun", cikti)
        self.assertIn("['Ada', 'Ece']", cikti)

    def test_sinav_ogrenci_sayisi(self):
        cikti = calistir("sinav_bilgisi_listesi_olusturma.py", "1", "P101", "Python", "01.01.2027", "25")
        self.assertIn("'ogrenci_sayisi': 25", cikti)

    def test_sayfalama_sinir_durumlari(self):
        sayfalama = runpy.run_path(str(ROOT / "kayit_sayfa_sayisi_hesaplama.py"))["sayfalama"]
        self.assertEqual(sayfalama(0, 10), (0, 0))
        self.assertEqual(sayfalama(20, 10), (2, 10))
        self.assertEqual(sayfalama(47, 10), (5, 7))
        with self.assertRaises(ValueError):
            sayfalama(10, 0)

    def test_sifre_tekrari(self):
        cikti = calistir("kullanici_kayit_formu.py", "1", "test", "a", "b", "c", "c", "test@example.com", "000")
        self.assertIn("Şifreler eşleşmiyor", cikti)


class UrunTestleri(unittest.TestCase):
    def test_urun_listeleme(self):
        cikti = calistir("urun_listeleme_menusu.py", "1")
        self.assertIn("Elma (1 kg): 35.00 TL", cikti)
        self.assertIn("Deterjan (3 kg): 250.00 TL", cikti)

    def test_tekli_urun(self):
        self.assertIn("Sepet tutarı: 35.00 TL", calistir("urun_sepeti.py", "1", "1"))

    def test_coklu_urun_ve_gecersiz_kod(self):
        cikti = calistir("urun_sepeti.py", "2", "abc", "1", "3", "999", "Q")
        self.assertIn("Geçersiz ürün kodu", cikti)
        self.assertIn("Ürün bulunamadı", cikti)
        self.assertIn("Sepet tutarı: 67.50 TL", cikti)


if __name__ == "__main__":
    unittest.main()
