diameter = float(input('Masukkan Diameter : '))
jari = diameter / 2
kel_lingkaran = 3.14 / diameter
luas_lingkaran = 3.14 * jari * jari
volumebola = 1/6 * 3.14 * diameter * diameter * diameter
tinggitabung = float(input('Masukkan tinggi tabung : '))
volumetabung = 3.14 * jari * jari * tinggitabung

print('Jari-jari : ',jari)
print('Keliling lingkaran : ',kel_lingkaran)
print('Luas Lingkaran : ',luas_lingkaran)
print('Volume Bola : ',volumebola)
print('Volume Tabung : ',volumetabung)
