print("-----Aturan Beasiswa-----")
nilai_rapor = 90
print("Nilai Ucup :", nilai_rapor)
penghasilan_ortu = 4000000

if (nilai_rapor >= 90) and (penghasilan_ortu < 5000000):
    print("Anda Mendapatkan Beasiswa Penuh")
elif (nilai_rapor >= 85) and (penghasilan_ortu < 8000000):
    print("Anda Mendapatkan Beasiswa 50%")
else:
    print("Mohon maaf anda tidak mendapatkan Beasiswa")