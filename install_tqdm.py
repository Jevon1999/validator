import subprocess
import sys

def install_tqdm():
    print("=" * 60)
    print("INSTALASI DEPENDENSI")
    print("=" * 60)
    print("\nMenginstal modul tqdm yang dibutuhkan...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "tqdm"])
        print("\ntqdm berhasil diinstal!")
        print("\nSekarang Anda dapat menjalankan script credential_validator.py")
    except Exception as e:
        print(f"\nTerjadi kesalahan saat menginstal tqdm: {e}")
        print("\nAnda dapat menginstal manual dengan perintah:")
        print("pip install tqdm")
    
    print("\nTekan Enter untuk keluar...")
    input()

if __name__ == "__main__":
    install_tqdm()
