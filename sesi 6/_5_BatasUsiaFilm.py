print("List film: ", "\n", "1. Film semua umur", "\n", "2. Film Remaja", "\n", "3. Film Dewasa")

Input_Usia = int(input("Masukkan usia anda: "))
Kategori_film = input("Masukkan kategori film: ")

if (Input_Usia >= 13) and (Kategori_film == "Remaja".lower()):
    print("Kamu dapat menonton film kategori remaja")
elif (Input_Usia >= 18) and (Kategori_film == "Dewasa".lower()):
    print("Kamu dapat menonton film kategori dewasa")
elif (Input_Usia >=0) and (Kategori_film == "Semua Umur".lower()):
    print("Kamu dapat menonton kategori film semua umur")
else:
    print("Maaf kamu blm cukup umur")
