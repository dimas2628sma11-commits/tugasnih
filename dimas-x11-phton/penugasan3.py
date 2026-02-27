# Program untuk menghitung dan mencetak bilangan ganjil dan genap

awal = int(input("Masukkan angka awal: "))
akhir = int(input("Masukkan angka akhir: "))

ganjil = []
genap = []

for angka in range(awal, akhir + 1):
    if angka % 2 == 0:
        genap.append(angka)
    else:
        ganjil.append(angka)

print("\nBilangan Genap:")
for g in genap:
    print(g, end=" ")

print("\n\nBilangan Ganjil:")
for g in ganjil:
    print(g, end=" ")

print("\n\nJumlah bilangan genap:", len(genap))
print("Jumlah bilangan ganjil:", len(ganjil))