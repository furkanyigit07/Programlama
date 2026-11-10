siniflar = [

   {                             

       "kod": "B101",

       "ad": "Bilgisayar Laboratuvarı 1",

       "tur": "bilgisayar",

       "saatler": {

           "09:00": "dolu", "10:00": "boş", "11:00": "dolu",

           "12:00": "boş", "13:00": "dolu", "14:00": "boş",

           "15:00": "dolu", "16:00": "boş", "17:00": "boş"

        }

    },

    {

       "kod": "B102",

       "ad": "Bilgisayar Laboratuvarı 2",

       "tur": "bilgisayar",

       "saatler": {

           "09:00": "boş", "10:00": "dolu", "11:00": "dolu",

           "12:00": "dolu", "13:00": "boş", "14:00": "boş",

           "15:00": "dolu", "16:00": "dolu", "17:00": "boş"

        }

    },

    {

       "kod": "B103",

       "ad": "Bilgisayar Laboratuvarı 3",

       "tur": "bilgisayar",

        "saatler": {

           "09:00": "dolu", "10:00": "dolu", "11:00": "boş",

           "12:00": "boş", "13:00": "boş", "14:00": "dolu",

           "15:00": "boş", "16:00": "dolu", "17:00": "dolu"

        }

    },

    {

       "kod": "B104",

       "ad": "Bilgisayar Laboratuvarı 4",

       "tur": "bilgisayar",

       "saatler": {

           "09:00": "boş", "10:00": "boş", "11:00": "dolu",

           "12:00": "dolu", "13:00": "dolu", "14:00": "boş",

           "15:00": "boş", "16:00": "boş", "17:00": "dolu"

        }

    },

    {

       "kod": "B105",

       "ad": "Bilgisayar Laboratuvarı 5",

       "tur": "bilgisayar",

       "saatler": {

           "09:00": "dolu", "10:00": "boş", "11:00": "boş",

           "12:00": "dolu", "13:00": "boş", "14:00": "dolu",

           "15:00": "dolu", "16:00": "boş", "17:00": "dolu"

        }

    },

    {

       "kod": "D101",

       "ad": "Normal Derslik 1",

       "tur": "normal",

       "saatler": {

           "09:00": "boş", "10:00": "dolu", "11:00": "boş",

           "12:00": "dolu", "13:00": "dolu", "14:00": "boş",

           "15:00": "dolu", "16:00": "boş", "17:00": "boş"

        }

    },

    {

       "kod": "D102",

       "ad": "Normal Derslik 2",

       "tur": "normal",

       "saatler": {

           "09:00": "dolu", "10:00": "dolu", "11:00": "boş",

           "12:00": "boş", "13:00": "dolu", "14:00": "dolu",

           "15:00": "boş", "16:00": "boş", "17:00": "dolu"

        }

    },

    {

       "kod": "D103",

        "ad": "Normal Derslik 3",

       "tur": "normal",

       "saatler": {

           "09:00": "boş", "10:00": "boş", "11:00": "dolu",

           "12:00": "dolu", "13:00": "boş", "14:00": "boş",

           "15:00": "dolu", "16:00": "dolu", "17:00": "boş"

        }

    },

    {

       "kod": "D104",

       "ad": "Normal Derslik 4",

       "tur": "normal",

       "saatler": {

           "09:00": "dolu", "10:00": "boş", "11:00": "dolu",

           "12:00": "boş", "13:00": "dolu", "14:00": "boş",

           "15:00": "boş", "16:00": "dolu", "17:00": "dolu"

        }

    },

    {

       "kod": "D105",

       "ad": "Normal Derslik 5",

       "tur": "normal",

       "saatler": {

           "09:00": "boş", "10:00": "dolu", "11:00": "dolu",

            "12:00": "boş", "13:00": "boş", "14:00": "dolu",

           "15:00": "dolu", "16:00": "boş", "17:00": "boş"

        }

    }

]
while True:
    kullanici_saat = input("saatinizi giriniz ")
    kullanici_tur = input("sınıf türünü giriniz ")
    for sinif in siniflar:
        if kullanici_saat in sinif["saatler"] and sinif["saatler"][kullanici_saat] == "dolu" and sinif["tur"] == kullanici_tur:
            print(f"{sinif['ad']} sınıfı {kullanici_saat} saatinde dolu")
    else:
        print("Girilen saat için dolu sınıf bulunamadı")
