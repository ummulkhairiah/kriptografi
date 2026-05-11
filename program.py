import hashlib
database = {}

# REGISTRASI
username = input("Masukkan username: ")
password = input("Masukkan password: ")

# Hash password
hash_password = hashlib.sha256(password.encode()).hexdigest()

# Simpan data
database[username] = hash_password

print("\nRegistrasi berhasil!")
print("Hash Password:", hash_password)

# LOGIN
print("\n=== LOGIN ===")

login_user = input("Username: ")
login_pass = input("Password: ")

# Hash password login
login_hash = hashlib.sha256(login_pass.encode()).hexdigest()

# Verifikasi
if login_user in database:
    if database[login_user] == login_hash:
        print("Login berhasil!")
    else:
        print("Password salah!")
else:
    print("Username tidak ditemukan!")