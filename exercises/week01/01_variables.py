r"""
WEEK 1 — Variables, Data Types, Operators, Input/Output
Jalankan:  python C:\Learning\Python\exercises\week01\01_variables.py
Aturan: ketik sendiri, jangan copy-paste. Isi bagian TODO.
"""

# === BAGIAN 1: Variables & Data Types ===
# Buat variabel: nama (str), umur (int), tinggi (float), sudah_kuliah (bool)
# Lalu print tipe masing-masing pakai type()
nama = "Chondro"          # TODO: ganti dengan namamu
# TODO: buat variabel umur, tinggi, sudah_kuliah di bawah ini
age = 25
height = 161.5
sudah_kuliah = True

# === BAGIAN 2: f-string ===
# Buat satu kalimat perkenalan pakai f-string yang menampilkan semua variabel di atas
# Contoh yang diharapkan: "Halo, aku Budi, umur 20 tahun."
# TODO: tulis di bawah
print(f"Perkenalkan nama saya {nama} dengan umur {age} dengan tinggi {height} dan Sudah kuliah{sudah_kuliah}")


# === BAGIAN 3: Operators ===
# Hitung: rata-rata dari 3 angka (buat 3 variabel angka), lalu print hasilnya
# TODO: tulis di bawah
number1 = 20
number2 = 12
number3 = 22

print(f"Rata rata dari 3 angka adalah { (number1 + number2 + number3) / 3 }")

# === BAGIAN 4: Input dari user ===
# Minta nama & umur user, lalu sapa mereka dengan f-string
# Petunjuk: nama = input("Siapa namamu? ")
# TODO: tulis di bawah (jalankan file ini, ketik input di terminal)
nama = input("Siapa namamu? ")
age = input("Berapa umurmu? ")
print(f"Nama saya : {nama} umur saya : {age}")

print("=== Week 1 starter siap. Isi TODO lalu jalankan ulang. ===")
