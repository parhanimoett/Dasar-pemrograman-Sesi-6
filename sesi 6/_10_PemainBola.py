print("=====Klub sepak bola PERSEGI FC=====")

no_punggung = int(input("Masukkan no. Punggung: "))
print("----------------------------------------")

print("Pemain tersebut bisa menjadi posisi: ")
if (no_punggung % 2 == 0):
    print("Target Attacker")
    if (no_punggung >= 50) and (no_punggung <=100):
        print("Captain Team")
elif (no_punggung % 2 == 1):
    print("Defender")
    if(no_punggung > 90):
        print("Playmaker")
    if(no_punggung %3 == 0) and (no_punggung % 5 == 0):
        print("Keeper")