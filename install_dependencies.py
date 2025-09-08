import sys
import subprocess

def install_dependencies():
    """Menginstal semua dependensi yang diperlukan untuk credential_validator."""
    print("=" * 60)
    print("INSTALASI DEPENDENSI VALIDATOR KREDENSIAL")
    print("=" * 60)
    
    dependencies = [
        "requests",
        "pandas",
        "openpyxl",  # Diperlukan untuk membaca file Excel dengan pandas
        "tqdm"       # Untuk progress bar
    ]
    
    print(f"\nMenginstal {len(dependencies)} paket yang diperlukan...")
    
    for dep in dependencies:
        print(f"\nMenginstal {dep}...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", dep])
            print(f"{dep} berhasil diinstal.")
        except subprocess.CalledProcessError:
            print(f"Gagal menginstal {dep}. Coba instal secara manual dengan 'pip install {dep}'")
    
    print("\nProses instalasi dependensi selesai.")
    print("Anda sekarang dapat menjalankan 'python credential_validator.py'")

if __name__ == "__main__":
    try:
        install_dependencies()
    except KeyboardInterrupt:
        print("\nInstalasi dibatalkan oleh pengguna.")
    except Exception as e:
        print(f"\nTerjadi kesalahan: {e}")
