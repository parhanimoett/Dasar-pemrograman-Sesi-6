print("Diskon sebuah toko: ")
print("1. Belanja lebih dari/sama dengan Rp500.000 mendapat diskon 20%")
print("2. Belanja lebih dari/sama dengan Rp250.000 mendapat diskon 10%")
print("3. Belanja kurang dari Rp250.000 tidak mendapat diskon")

print("----------------------------------------------------")

Input_belanja = int(input("Total belanja:Rp"))

if Input_belanja >= 500000:
    print("Anda mendapat diskon 20%")
    diskon = Input_belanja * (20/100)
    total = Input_belanja - diskon
    print("----------------------------------------------------")
    print("Total yg dibayar:Rp",total )
elif Input_belanja >= 250000:
    print("Anda mendapat diskon 10%")
    diskon = Input_belanja * (10/100)
    total = Input_belanja - diskon
    print("----------------------------------------------------")
    print("Total yg dibayar:Rp",total )
else:
    print("Mohon maaf anda tidak mendapat diskon")
    print("----------------------------------------------------")
    print("Total yg dibayar:Rp",Input_belanja )