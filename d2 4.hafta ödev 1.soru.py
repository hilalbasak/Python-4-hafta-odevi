while True:
    giris=input("çarpım tablosu için bir sayı giriniz:")

    if not giris.isdigit():
        print("Lütfen geçerli bir sayi giriniz!")
        continue
    
    n=int(giris)
    break
    
for satır in range(1,n+1):
    for sütun in range(1,n+1):
        print(satır*sütun,end="\t")
    print()





"""
1.Ödev sorusu: çarpım tablosu
	1-10 arası tablo(satır/sütun)
	hizalı çıktı(formatlama)
	Opsiyonel:Kullanıcı n seçsin
    
Kullanıcı girdisi kontrolü için isdigit fonksiyonunu ekledim.
"""