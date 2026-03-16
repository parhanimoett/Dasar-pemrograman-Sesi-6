print("===== Usia =====")
input_usia = int(input("Masukkan usia anda: "))

if (input_usia >= 0) and (input_usia <=12):
    print("Usia anda termasuk anak - anak")
elif (input_usia > 12) and (input_usia <= 17):
    print("Usia anda termasuk Remaja")
elif (input_usia > 17) and (input_usia <= 59):
    print("Usia anda termasuk Dewasa")
elif (input_usia > 60):
    print("Usia anda termasuk Lansia")
else:
    print("Anda bukan manusia")