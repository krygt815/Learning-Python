#1adim.py

urun_adi= input("urun adi girin:kurutmaMakinesi")
fiyat= float(input("Fiyat girin: "))
adet= int(input("Adet girin: "))

#2adim %10 indirim
toplam= fiyat*adet
indirimli_fiyat= toplam*0.90

#sonuc.py
print(f"{urun_adi} icin indirimli tutar:{indirimli_fiyat:.2f} TL")