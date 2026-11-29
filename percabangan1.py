nilaiTugas = int(input('Masukkan Nilai Tugas Anda : '))
nilaiUTS = int(input('Masukkan Nilai UTS Anda : '))
nilaiUAS = int(input('Masukkan Nilai UAS Anda : '))

nilaiAkhir = (nilaiTugas * 0.25) + (nilaiUTS * 0.35) + (nilaiUAS * 0.40)

print('Nilai anda adalah : ')
print('Tugas : ', nilaiTugas)
print('UTS : ',nilaiUTS)
print('UAS : ',nilaiUAS)
print('Nilai Akhir : ',nilaiAkhir)


if nilaiAkhir >= 80:
    print('Selamat, anda lulus!')
else:
    print('Maaf, anda tidak lulus')