print("Harga Tiket Masuk :")
print("Anak - anak = Rp10.000")
print("Remaja = Rp15.000")
print("Dewasa = Rp25.000")
print("Lansia = Gratis")

print("----------------------------------------------")

tiket1 = int(input("Isikan Umur Tiket 1: "))
if (tiket1 >= 0) and (tiket1 <= 12) :
        print("Usia Anda termasuk Anak - anak")
        tiket_anak = 10000
        jml_tiket = int(input("Masukkan jml tiket: "))
        total1 = tiket_anak * jml_tiket
        print("Total : ", total1)
elif (tiket1 > 12) and (tiket1 <= 17) :
        print("Usia Anda termasuk Remaja")
        tiket_remaja = 15000
        jml_tiket = int(input("Masukkan jml tiket: "))
        total1 = tiket_remaja * jml_tiket
        print("Total : ", total1)
elif (tiket1 > 17) and (tiket1 <= 59) :
        print("Usia Anda termasuk Dewasa")
        tiket_dewasa = 25000
        jml_tiket = int(input("Masukkan jml tiket: "))
        total1 = tiket_dewasa * jml_tiket
        print("Total : ", total1)
elif tiket1 > 60:
        print("Usia Anda termasuk Lansia")
        total1 = 0
        print("Total : Gratis ")
else:
    print("Anda bukan manusia")

print("----------------------------------------------")


tiket2 = int(input("Isikan Umur Tiket 2: "))
if (tiket2 >= 0) and (tiket2 <= 12) :
        print("Usia Anda termasuk Anak - anak")
        tiket_anak = 10000
        jml_tiket = int(input("Masukkan jml tiket: "))
        total2 = tiket_anak * jml_tiket
        print("Total : ", total2)
elif (tiket2 > 12) and (tiket2 <= 17) :
        print("Usia Anda termasuk Remaja")
        tiket_remaja = 15000
        jml_tiket = int(input("Masukkan jml tiket: "))
        total2 = tiket_remaja * jml_tiket
        print("Total : ", total2)
elif (tiket2 > 17) and (tiket2 <= 59) :
        print("Usia Anda termasuk Dewasa")
        tiket_dewasa = 25000
        jml_tiket = int(input("Masukkan jml tiket: "))
        total2 = tiket_dewasa * jml_tiket
        print("Total : ", total2)
elif tiket2 > 60:
        print("Usia Anda termasuk Lansia")
        total2 = 0
        print("Total : Gratis ")
else:
    print("Anda bukan manusia")

print("----------------------------------------------")

tiket3 = int(input("Isikan Umur Tiket 3: "))
if (tiket3 >= 0) and (tiket3 <= 12) :
        print("Usia Anda termasuk Anak - anak")
        tiket_anak = 10000
        jml_tiket = int(input("Masukkan jml tiket: "))
        total3 = tiket_anak * jml_tiket
        print("Total : ", total3)
elif (tiket3 > 12) and (tiket3 <= 17) :
        print("Usia Anda termasuk Remaja")
        tiket_remaja = 15000
        jml_tiket = int(input("Masukkan jml tiket: "))
        total3 = tiket_remaja * jml_tiket
        print("Total : ", total3)
elif (tiket3 > 17) and (tiket3 <= 59) :
        print("Usia Anda termasuk Dewasa")
        tiket_dewasa = 25000
        jml_tiket = int(input("Masukkan jml tiket: "))
        total3 = tiket_dewasa * jml_tiket
        print("Total : ", total3)
elif tiket3 > 60:
        print("Usia Anda termasuk Lansia")
        total3 = 0
        print("Total : Gratis ")
else:
    print("Anda bukan manusia")

print("----------------------------------------------")


print("Total yang harus di bayar: ", total1 + total2 + total3)
