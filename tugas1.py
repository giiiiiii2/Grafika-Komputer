import math

def hitung_2d():
    while True:
        print("\n=== PROGRAM PERHITUNGAN BANGUN 2D ===")
        print("1. Lingkaran")
        print("2. Persegi")
        print("3. Persegi Panjang")
        print("0. Kembali ke menu utama")
        
        pilih = int(input("Pilih bangun 2D (0-2): "))
        
        if pilih == 1:
            r = float(input("Masukkan jari-jari lingkaran: "))
            luas = math.pi * r ** 2
            keliling = 2 * math.pi * r
            print(f"Luas Lingkaran = {luas:.2f}")
            print(f"Keliling Lingkaran = {keliling:.2f}")
        
        elif pilih == 2:
            sisi = float(input("Masukkan sisi persegi: "))
            luas = sisi ** 2
            keliling = 4 * sisi
            print(f"Luas Persegi = {luas:.2f}")
            print(f"Keliling Persegi = {keliling:.2f}")
            
        elif pilih == 3:
            panjang = float(input("Masukkan panjang persegi panjang: "))
            lebar = float(input("Masukkan lebar persegi panjang: "))
            luas = panjang * lebar
            keliling = 2 * (panjang + lebar)
            print(f"Luas Persegi Panjang = {luas:.2f}")
            print(f"Keliling Persegi Panjang = {keliling:.2f}")


        elif pilih == 0:
            break
        else:
            print("Pilihan tidak valid!")

def hitung_3d():
    while True:
        print("\n=== PROGRAM PERHITUNGAN BANGUN 3D ===")
        print("1. Balok")
        print("2. Kubus")
        print("0. Kembali ke menu utama")
        
        pilih = int(input("Pilih bangun 3D (0-2): "))
        
        if pilih == 1:
            p = float(input("Masukkan panjang balok: "))
            l = float(input("Masukkan lebar balok: "))
            t = float(input("Masukkan tinggi balok: "))
            volume = p * l * t
            luas_permukaan = 2 * (p*l + p*t + l*t)
            print(f"Volume Balok = {volume:.2f}")
            print(f"Luas Permukaan Balok = {luas_permukaan:.2f}")
        
        elif pilih == 2:
            sisi = float(input("Masukkan sisi kubus: "))
            volume = sisi ** 3
            luas_permukaan = 6 * (sisi ** 2)
            print(f"Volume Kubus = {volume:.2f}")
            print(f"Luas Permukaan Kubus = {luas_permukaan:.2f}")
        
        elif pilih == 0:
            break
        else:
            print("Pilihan tidak valid!")

# Program utama
while True:
    print("\n=== MENU UTAMA ===")
    print("1. Perhitungan 2D")
    print("2. Perhitungan 3D")
    print("0. Keluar")
    
    menu = int(input("Pilih menu (0-2): "))
    
    if menu == 1:
        hitung_2d()
    elif menu == 2:
        hitung_3d()
    elif menu == 0:
        print("Terima kasih sudah menggunakan program ini!")
        break
    else:
        print("Pilihan tidak valid!")
