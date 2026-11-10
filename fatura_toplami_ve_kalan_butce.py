#bir dizi başlangıcta boş olacak faturalar olucak su elektirik doğalgaz internet faturalartı kullanıcıya şuanki bütcesini sor faturaların hepsi bir sözlük içinde tutulcak en son fatura toplmı kullanıcı bütçesinden çıkan miktarı yazdıracak ve kullanıcıya kalan bütçesini gösterecek
faturalar = []
butce = float(input("Şuanki bütçenizi giriniz: "))
for i in range(4):
    dogalgaz = float(input("Doğalgaz faturasının tutarını giriniz: "))
    elektrik = float(input("Elektrik faturasının tutarını giriniz: "))
    su = float(input("Su faturasının tutarını giriniz: "))
    internet = float(input("İnternet faturasının tutarını giriniz: "))
    faturalar.append({"ad": "Doğalgaz","tutar": dogalgaz ,
                      "ad": "Elektrik","tutar": elektrik ,
                      "ad": "Su","tutar": su ,
                      "ad": "İnternet","tutar": internet 
                      })
    kalan_butce = butce - (dogalgaz + elektrik + su + internet)
    print(f"Fatura toplamı: {dogalgaz + elektrik + su + internet}")
    print(f"Kalan bütçe: {kalan_butce}")
    
