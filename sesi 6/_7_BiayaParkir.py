print("Aturan Parkir: ", "\n", "1. Mobil : Rp5.000/jam", "\n", "2. Motor : Rp2000/jam")

mobil = 5000
motor = 2000

input_kendaraan = input("Jenis kendaraan: ".lower())
lama_parkir = int(input("lama parkir (jam): "))

print("-------------------------------------------")

if input_kendaraan == "motor":
    biaya = motor * lama_parkir
    print("tarif parkir:Rp",biaya )
    if lama_parkir > 5:
        biaya += 10000
        print("dikarenakan anda parkir lebih dari 5 jam, maka dikenakan tarif tambahan")
        print("biaya akhir:Rp", biaya)
elif input_kendaraan == "mobil":
    biaya = mobil * lama_parkir
    print("tarif parkir:Rp",biaya)
    if lama_parkir > 5:
        biaya += 10000
        print("dikarenakan anda parkir lebih dari 5 jam, maka dikenakan tarif tambahan")
        print("biaya akhir:Rp", biaya)
