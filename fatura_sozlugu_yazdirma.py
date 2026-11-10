faturalar={
    "Doğalgaz": 
    {
    "abone_no": 123,
    "tutar": 500
    },
    "Elektrik":
    {
    "abone_no": 1234,
    "tutar": 300
    },
    "Su":
    {
    "abone_no": 12345,
    "tutar": 200
    },
    "İnternet": 
    {
    "abone_no": 123456,
    "tutar": 100
    }      
}
for fatura_turu in faturalar:
    print(f"{fatura_turu} faturası tutarı: {faturalar[fatura_turu]['tutar']}")

#kullanıcıya kaç sayı girmesini sor sayılar adında bir tane dizi kullanıcıdının girdiği sayıları bu dizide tutularak yazdırılacak