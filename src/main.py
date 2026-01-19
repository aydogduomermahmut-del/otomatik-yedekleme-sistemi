import shutil
import datetime
import os
import time

# --- AYARLAR ---
KAYNAK = "./belgelerim"  # Yedeklenecek klasör
HEDEF = "./yedekler"     # Yedeklerin gideceği yer
SURE = 15                # Kaç saniyede bir yedek alsın? (15 saniye)

def yedek_al():
    # Tarihi al
    zaman = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    # Dosya ismini hazırla
    dosya_ismi = f"yedek_{zaman}"
    tam_yol = os.path.join(HEDEF, dosya_ismi)

    try:
        # Zip yap
        shutil.make_archive(tam_yol, 'zip', KAYNAK)
        print(f"[{zaman}] BASARILI: Yedek alındı -> {dosya_ismi}.zip")
    except Exception as e:
        print(f"Hata: {e}")

if __name__ == "__main__":
    # Klasörleri otomatik oluştur (Hata vermesin diye)
    if not os.path.exists(KAYNAK):
        os.makedirs(KAYNAK)
        # İçine test dosyası koy
        with open(f"{KAYNAK}/test.txt", "w") as f:
            f.write("Bu dosya yedekleme testi icin var.")
            
    if not os.path.exists(HEDEF):
        os.makedirs(HEDEF)

    print("--- OTOMATIK YEDEKLEME SISTEMI (CRONJOB) ---")
    print("Durdurmak icin CTRL ve C tusuna ayni anda bas.")
    print(f"Sistem calisiyor... Her {SURE} saniyede bir yedek alacak.\n")
    
    # Sonsuz döngü
    while True:
        yedek_al()
        time.sleep(SURE)