jumlah_buku = int(input("Pinjam buku berapa : "))
lama_pinjam = int(input("Pinjam buku untuk berapa hari : "))

if lama_pinjam > 7:
    hari_terlambat = lama_pinjam - 7
    denda = hari_terlambat * 2000 * jumlah_buku
    print("Jumlah buku yang dipinjam", jumlah_buku)
    print("Anda meminjam buku selama", lama_pinjam, "hari")
    print("Anda terlambat mengembalikan buku selama", hari_terlambat, "hari")
    print("Denda keterlambatan Anda adalah Rp", denda)

else:
    print("Jumlah buku yang dipinjam:", jumlah_buku)
    print("Lama peminjaman:", lama_pinjam, "hari")