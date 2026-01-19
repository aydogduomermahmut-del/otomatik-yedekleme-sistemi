import shutil
import datetime
import os
import time
import logging

# --- GEREKSİNİM 3: Loglama Ayarları ---
# Yapılan her işlemi 'sistem_kayitlari.log' dosyasına yazar.
logging.basicConfig(filename='sistem_kayitlari.log', level=logging.INFO,
                    format='%(asctime)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S')

def yedek_al(kaynak_klasor, hedef_klasor):
    zaman = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    dosya_ismi = f"yedek_{zaman}"
    tam_yol = os.path.join(hedef_klasor, dosya_ismi)

    try:
        shutil.make_archive(tam_yol, 'zip', kaynak_klasor)
        mesaj = f"BASARILI: '{kaynak_klasor}' yedeklendi -> {dosya_ismi}.zip"
        print(mesaj)        # Ekrana yaz
        logging.info(mesaj) # Dosyaya kaydet (Log)
    except Exception as e:
        hata = f"HATA OLUSTU: {e}"
        print(hata)
        logging.error(hata)

# --- GEREKSİNİM 2: Görev Ekleme Sihirbazı ---
def kurulum_sihirbazi():
    print("\n--- YENI YEDEKLEME GOREVI SIHIRBAZI ---")
    
    # Kullanıcıdan klasör iste (Boş geçerse varsayılanı kullan)
    print("1. Hangi klasor yedeklensin? (Varsayilan: ./belgelerim)")
    girilen_kaynak = input("   Klasor Yolu: ").strip()
    if not girilen_kaynak: girilen_kaynak = "./belgelerim"

    print("\n2. Yedekler nereye kaydedilsin? (Varsayilan: ./yedekler)")
    girilen_hedef = input("   Hedef Yolu: ").strip()
    if not girilen_hedef: girilen_hedef = "./yedekler"

    print("\n3. Kac saniyede bir yedek alinsin? (Varsayilan: 60)")
    try:
        girilen_sure = input("   Saniye: ").strip()
        if not girilen_sure:
            sure = 60
        else:
            sure = int(girilen_sure)
    except:
        print("   ! Gecersiz sayi, 60 saniye ayarlandi.")
        sure = 60
        
    return girilen_kaynak, girilen_hedef, sure

if __name__ == "__main__":
    # Sihirbazı başlat
    kaynak, hedef, sure = kurulum_sihirbazi()

    # Klasörleri oluştur
    if not os.path.exists(kaynak):
        os.makedirs(kaynak)
        with open(os.path.join(kaynak, "test.txt"), "w") as f:
            f.write("Otomatik olusturulan test dosyasi.")
            
    if not os.path.exists(hedef):
        os.makedirs(hedef)

    # --- GEREKSİNİM 1: İnsan Okunabilir Bilgi ---
    print("\n" + "="*40)
    print(f"GOREV BASLATILDI")
    print(f"Kaynak  : {kaynak}")
    print(f"Hedef   : {hedef}")
    print(f"Periyot : Her {sure} saniyede bir")
    print("="*40 + "\n")
    
    logging.info(f"Sistem baslatildi. Kaynak: {kaynak}, Periyot: {sure}sn")

    while True:
        yedek_al(kaynak, hedef)
        time.sleep(sure)