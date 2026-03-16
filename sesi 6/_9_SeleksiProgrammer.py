nilai_coding = int(input("Masukkan nilai: "))
nilai_interview = input("Grade (A/B/C/D): ")

print("---------------------------------------")

if nilai_coding > 80:
    hasil_coding = "LOLOS"
elif (nilai_coding >= 60) and (nilai_coding <= 80):
    hasil_coding = "DIPERTIMBANGKAN"
else:
    hasil_coding = "GAGAL"

print("Hasil coding : ", hasil_coding)

if (nilai_interview == "A") or (nilai_interview == "B") :
    hasil_interview = "LOLOS"
else:
    hasil_interview = "GAGAL"
print("Hasil interview : ", hasil_interview)

if (hasil_coding == "LOLOS" or hasil_coding == "DIPERTIMBANGKAN") and (hasil_interview == "LOLOS"):
    print("Selamat Kamu Berhasil Menjadi Calon Programmer")
else:
    print("Maaf Kamu Belum Berhasil Menjadi Calon Programmer")
