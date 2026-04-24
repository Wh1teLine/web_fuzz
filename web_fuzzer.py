import urllib.request
import urllib.error
import concurrent.futures
import threading
from datetime import datetime
import sys
import ssl

# Lock untuk print agar output antar thread tidak berantakan
print_lock = threading.Lock()

# Wordlist bawaan. Dalam skenario nyata, hacker/pentester memiliki wordlist (file teks) 
# yang berisi ribuan bahkan jutaan kata (seperti Seclists/DirBuster).
DEFAULT_WORDLIST = [
    "admin", "login", "admin_panel", "dashboard", "backup",
    "backup.zip", "config", "config.php", "test", "dev",
    "db", "data", "upload", "uploads", ".env", "robots.txt",
    "phpmyadmin", "mysql", "api", "server-status", "old",
    "index.php.bak", "wp-admin", "wp-login.php"
]

def check_path(base_url, path):
    """
    Mengecek satu path spesifik pada URL.
    """
    # Menghapus '/' di ujung base_url jika ada, agar rapi saat disambung
    if base_url.endswith('/'):
        base_url = base_url[:-1]
        
    full_url = f"{base_url}/{path}"
    
    # Abaikan verifikasi sertifikat SSL untuk target lokal/testing
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    try:
        # Menyamarkan bot kita seolah-olah adalah browser Chrome sungguhan (User-Agent Spoofing)
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/100.0.0.0'}
        req = urllib.request.Request(full_url, headers=headers)
        
        # Kirim request HTTP GET
        response = urllib.request.urlopen(req, timeout=3, context=ctx)
        
        # Jika berhasil mendapat respon tanpa error, biasanya itu HTTP 200 OK
        if response.getcode() == 200:
            with print_lock:
                print(f"[+] [200 OK] DITEMUKAN: {full_url}")
                
    except urllib.error.HTTPError as e:
        # Menangkap status spesifik dari server
        with print_lock:
            # 403 artinya Forbidden (Server menolak memberi akses, TAPI file/folder itu ADA!)
            if e.code == 403:
                print(f"[*] [403 FORBIDDEN]: {full_url}")
            # 401 artinya butuh password (Authentication Required)
            elif e.code == 401:
                print(f"[*] [401 AUTH REQ] : {full_url}")
            # 404 (Not Found) diabaikan saja
            # Kode 500 (Internal Server Error)
            elif e.code == 500:
                print(f"[!] [500 ERROR]    : {full_url}")
    except urllib.error.URLError:
        # Terjadi jika server sama sekali tidak bisa dijangkau atau salah ketik URL
        pass
    except Exception:
        pass

def start_fuzzer(target_url, threads):
    print("=" * 65)
    print("Memulai Web Directory Fuzzer / Brute-Force...")
    print(f"Target      : {target_url}")
    print(f"Jumlah Path : {len(DEFAULT_WORDLIST)} kata (Wordlist Bawaan)")
    print(f"Waktu Mulai : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 65 + "\n")

    # Menggunakan ThreadPool untuk mempercepat pencarian (Multi-threading)
    with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as executor:
        for word in DEFAULT_WORDLIST:
            executor.submit(check_path, target_url, word)

    print("\n" + "=" * 65)
    print("Fuzzing Selesai!")

if __name__ == '__main__':
    print(r"""
 __      __   _     ___                     
 \ \    / /__| |__ | __|  _ ______ ___ _ _  
  \ \/\/ / -_) '_ \| _| || |_ /_ // -_) '_| 
   \_/\_/\___|_.__/|_| \_,_/__/__/\___|_|   
    """)
    print("WARNING: Alat pendeteksi kelemahan ini HANYA untuk edukasi dan")
    print("target yang Anda miliki secara sah (Bug Bounty / Server Lokal).\n")

    # Contoh Input: http://192.168.1.100 atau https://example.com
    target = input("Masukkan URL Target (contoh: http://192.168.1.131): ").strip()
    
    if not target.startswith("http://") and not target.startswith("https://"):
        print("[!] Format salah. Harap tambahkan http:// atau https:// di awal URL.")
        sys.exit()

    try:
        # 10 Thread sudah cukup untuk 20+ kata. Jika load ribuan kata, bisa pakai 50.
        thread_count = 10
        start_fuzzer(target, thread_count)
    except KeyboardInterrupt:
        print("\n[!] Dihentikan paksa oleh pengguna (Ctrl+C).")
        sys.exit()
