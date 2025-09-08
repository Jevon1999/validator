# Validator Kredensial Website

Script Python untuk memvalidasi kredensial website dengan fitur lengkap.

## Instalasi

1. Pastikan Python (versi 3.6+) sudah terinstal di sistem Anda
2. Instal semua dependensi yang diperlukan dengan salah satu cara berikut:

   **Menggunakan file batch:**
   ```
   install_requirements.bat
   ```

   **Atau menggunakan pip secara manual:**
   ```
   pip install -r requirements.txt
   ```

## Cara Penggunaan

1. Jalankan program dengan perintah: `python credential_validator.py`
2. Ikuti petunjuk di layar untuk:
   - Memasukkan path file input (.txt, .csv, atau .xlsx)
   - Memasukkan nama file output (.txt atau .csv)
   
Catatan: Program akan otomatis menggunakan file `penanda_login.txt` untuk endpoint login tanpa meminta input.

## Format File Input

Program menerima tiga format file input:

1. **File .txt**:
   ```
   domain:username:password
   domain2:username2:password2
   ```

2. **File .csv**:
   ```
   domain,username,password
   domain2,username2,password2
   ```

3. **File .xlsx**: Sheet pertama dengan kolom domain, username, password

## Format File Endpoint Login

File ini berisi daftar endpoint login yang akan dicoba, satu per baris:
```
login.php
admin/login.php
wp-login.php
admin
```

## Dependensi

Script ini membutuhkan beberapa paket Python:
- requests: Untuk melakukan HTTP request
- pandas: Untuk memproses file Excel
- openpyxl: Untuk membaca file Excel (digunakan oleh pandas)
- tqdm: Untuk menampilkan progress bar
- urllib3: Untuk komunikasi HTTP

## Format File Output

Hasil validasi akan disimpan dalam format yang dipilih:

1. **File .txt**: Format `domain|working_domain|username|password|endpoint|login_url|status_code` 
2. **File .csv**: Format kolom domain, working_domain, username, password, endpoint, login_url, status_code
