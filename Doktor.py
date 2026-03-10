# ========================================================================\
# Jumlah Pasien Hewan
# Login = Crud system
# ========================================================================/
# program untuk mendata pasien klinik khusus hewan

# Login Dokter

username = input("Masukkan Nama Dokter: ")
password = input("Masukkan password: ")

Namadokteryangbenar = print("Login berhasil, selamat pagi dan selamat bekerja!")

def login_Dokter():
    if  username and password ["Rizza"] == ["GoGoVegan"]:
        print("Login berhasil, selamat pagi dan selamat bekerja!")

    else:
        print("Login gagal! mohon keluar dari halaman ini")
    
    # -----Create-----
# Berfungsi untuk menampilkan jumlah pasien hewan yang telah terdaftar di klinik.
def tambah_pasien(jumlah_pasien):
    tambahan_pasien = input("Masukkan jumlah pasien hewan yang ingin diperiksa: ")
    jumlah_pasien += tambahan_pasien
    print(f"Jumlah pasien hewan saat ini: {jumlah_pasien}")
    return jumlah_pasien

# -----Update-----
# Berfungsi untuk memperbarui jumlah pasien hewan yang telah terdaftar di klinik.
def perbarui_pasien(jumlah_pasien):
    jumlah_pasien = (input("Masukkan jumlah pasien hewan yang ingin diperbarui: "))
    print(f"Jumlah pasien hewan saat ini: {jumlah_pasien}")
    return jumlah_pasien

# -----Delete-----
# berfungsi untuk menghapus data pasien hewan yang sudah diperiksa
def hapus_data(jumlah_pasien):
    dihapus = (input("Masukkan nama pasien yang akan di hapus: "))
    if dihapus <= jumlah_pasien:
         jumlah_pasien -= dihapus
         print(" jumlah pasien setelah dihapus: {jumlah_pasien}: ")
    else:
         print(" jumlah pasien yang harus di periksa: {jumlah_pasien}: ")
    return jumlah_pasien    

# Menu untuk memilih operasi CRUD
def menu():
    while True:
        print("Pilih menu:")
        print("1. jumlah pasien yang akan periksa di klinik")
        print("2. Update pasien yang sudah terdaftar di klinik")
        print("3. Hapus pasien yang sudah diperiksa")
        print("4. keluar")
    
        pilihan = input("Masukkan pilihan (1/2/3/4): ")

        if pilihan == '1':
            jumlah_pasien = tambah_pasien(jumlah_pasien)
        elif pilihan == '2':
            jumlah_pasien = perbarui_pasien(jumlah_pasien)
        elif pilihan == '3':
            jumlah_pasien = hapus_data(jumlah_pasien) 
        elif pilihan == '4':
            print("Keluar dari program.")
    
        else:
             print("Pilihan tidak valid. Silakan coba lagi.")  
menu()
     # Program selesai  