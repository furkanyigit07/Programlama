faturalar = {
    "Doğalgaz": {"abone_no": 123, "tutar": 500},
    "Elektrik": {"abone_no": 1234, "tutar": 300},
    "Su": {"abone_no": 12345, "tutar": 200},
    "İnternet": {"abone_no": 123456, "tutar": 100},
}

for fatura_turu, fatura in faturalar.items():
    print(f"{fatura_turu} faturası tutarı: {fatura['tutar']} TL")
