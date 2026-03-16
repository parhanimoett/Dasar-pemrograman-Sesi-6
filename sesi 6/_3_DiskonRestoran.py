print("Diskon Restoran")
print("Anak - anak : 50%")
print("Lansia : 30%")
print("-------------------------------------")
print("Harga Mie Ayam : 20000")
Mie_Ayam = 20000
print(" ")
Input_Usia = int(input("Masukkan Usia Anda: "))
print("-------------------------------------")

if (Input_Usia > 0) and (Input_Usia <= 12) :
    print("Usia anda termasuk Anak - anak")
    Bayar = Mie_Ayam * (50/100)
    total1 = Mie_Ayam - Bayar
    print("Total yang harus di bayar: Rp", total1)
elif Input_Usia > 60 :
    print("Usia anda termasuk Lansia")
    Bayar = Mie_Ayam * (30/100)
    total2 = Mie_Ayam - Bayar
    print("Total yang harus di bayar: Rp", total2)
else:
    print("Maaf anda tidak mendapatkan diskon")