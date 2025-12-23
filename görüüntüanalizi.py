import cv2
import numpy as np
import os

# Dosya isimlerini kontrol edelim
resim_adi = '10tl_ornek.jpg'

# Eğer resim klasörde yoksa hata verip kapansın
if not os.path.exists(resim_adi):
    print(f"HATA: '{resim_adi}' dosyası bulunamadı! Lütfen resmi klasöre ekle.")
    exit()

# 1. Referans resmi (aranacak 10 TL) gri tonlamalı oku
referans_resim = cv2.imread(resim_adi, 0)
w, h = referans_resim.shape[::-1] # Genişlik ve yükseklik al

# 2. Kamerayı başlat
kamera = cv2.VideoCapture(0)

print("Kamera açılıyor... Çıkmak için 'q' tuşuna bas.")

while True:
    ret, kare = kamera.read()
    if not ret:
        break
    
    # Kameradan gelen görüntüyü griye çevir
    gri_kare = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)

    # 3. Eşleştirme yap (Resim içinde resim arama)
    sonuc = cv2.matchTemplate(gri_kare, referans_resim, cv2.TM_CCOEFF_NORMED)

    # Benzerlik oranı %70 ve üzeri olanları bul
    esik_degeri = 0.7
    lokasyonlar = np.where(sonuc >= esik_degeri)

    # Bulunan yerleri kutu içine al
    for nokta in zip(*lokasyonlar[::-1]):
        cv2.rectangle(kare, nokta, (nokta[0] + w, nokta[1] + h), (0, 255, 0), 2)
        cv2.putText(kare, '10 TL', (nokta[0], nokta[1] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    # Ekranda göster
    cv2.imshow('Para Tespit Ekrani', kare)

    # 'q' tuşuna basınca çık
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

kamera.release()
cv2.destroyAllWindows()0