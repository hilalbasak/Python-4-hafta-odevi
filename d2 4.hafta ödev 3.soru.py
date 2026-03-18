import random

gizli=random.randint(1,100)
deneme_sayisi=0

while True:
    giris=input("Tahmininiz(1-100):")
    
    if not giris.isdigit():
        print("Lütfen geçerli bir sayi giriniz.")
        continue
    
    tahmin=int(giris)

    if tahmin<1 or tahmin>100:
        print("Lütfen 1 ile 100 arasında bir sayi giriniz.")
        continue
    
    deneme_sayisi+= 1
    
    if tahmin<gizli:
        print("Daha büyük bir sayı deneyiniz.")
    elif tahmin>gizli:
        print("Daha küçük bir sayı deneyiniz.")
    else:
        print(f"Bildiniz! Deneme sayısı:{deneme_sayisi}")
        break
    
"""
3. Ödev sorusu: Sayı tahmin oyunu
	Bilgisayar 1-100 arası rastgele sayı tutsun.
	Kullanıcı tahmin girsin;düşük/yüksek diye yönlendir.
	Doğruysa bitir ve kaç denemede bildiğini yazdır.
	Input doğrulama: sayı değilse tekrar sor.
"""