jenisBarang = str(input("Masukkan jenis barang : "))
hargaSatuan = int(input("Masukkan harga satuan : "))
jumlah = int(input("Masukkan jumlah Anda : "))

belanja = hargaSatuan * jumlah
if belanja > 75000:
    print("Anda mendapatkan diskon 40%")
    diskon = 0.4 * belanja
elif belanja > 50000:
    print("Anda mendapatkan diskon 30%")
    diskon = 0.3 * belanja
elif belanja > 30000:
    print("Anda mendapatkan diskon 20%")
    diskon = 0.2 * belanja
else:
    print("Anda tidak mendapatkan diskon")
    diskon = 0

print("diskon Anda sebesar", diskon)
total_bayar = belanja - diskon
print("anda membeli barang", jenisBarang ,"dengan harga satuan", hargaSatuan ,"sebanyak",jumlah,"dan total belanja anda adalah", total_bayar)   