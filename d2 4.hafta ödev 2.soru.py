adet=0
toplam=0
min_sayi=None
max_sayi=None
tek=0
cift=0

while True:
    sayi= input("Sayı giriniz (-1 çıkış):")
    if sayi=="-1":
        break
    if not sayi.isdigit():
        print("Hatali giris! Lütfen sayi giriniz.")
        continue
    
    sayi=int(sayi)
    
    toplam=toplam+sayi
    adet=adet+1
    
    if min_sayi is None or sayi<min_sayi:
        min_sayi=sayi
    
    if max_sayi is None or sayi>max_sayi:
        max_sayi=sayi
        
    if sayi %2==0:
        cift=cift+1
    
    else:
        tek=tek+1
        
if adet>0:
    ortalama=toplam/adet
    
    print(f"Sayılar toplamı: {toplam}")
    print(f"Sayı adedi: {adet}")
    print(f"Minimum sayi: {min_sayi}")
    print(f"Maximum sayi: {max_sayi}")
    print(f"Ortalama: {ortalama:.2f}")
    print(f"Tek sayılar: {tek}")
    print(f"Cift sayilar: {cift}")
    
else:
    print("Hiç sayi girilmedi.")
    
    
"""
2. Ödev sorusu: Basit istatistik
	Kullanıcıdan sayı al.(sentinel ile bitir)                     
	count,sum,min,max hesapla (count=adet  sum=toplam)
	Ortalama(count>0 kontrolü)
	Bonus: tek/çift sayma
    
Bu programda kulllanıcıdan sayılar alınarak temel istatistiksel hesaplamalar yapılacaktır.
Sentinel değer(-1) kullanılarak giriş sonlandırılacaktır.
Girilen sayılar üzerinden toplam, adet, minimum, maksimum ve ortalama hesaplanacaktır.
Tek ve çift sayı sayımı yapılacaktır.
Ayrıyeten bu istatistik programına son algoritma teori dersinde öğrendiğimiz isdigit
fonksiyonunu sayi dışındaki değerler girildiğinde programın hata vermemesi için ekledim.
 
"""