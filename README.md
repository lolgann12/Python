# Belajar Python Dasar — Materi Ujian

Kumpulan latihan Python dasar: variabel, tipe data, operator, input, dan percabangan.
Setiap file berdiri sendiri dan bisa dijalankan langsung.

## Cara Menjalankan

```bash
python "variabel1.py"
```

Butuh Python 3. Tidak ada library eksternal.

## Peta File

| File | Materi |
|---|---|
| `variabel1.py`, `variabel2.py` | Variabel, assignment, aturan penamaan |
| `tipe data1.py` – `tipe data3.py` | Tipe data & `type()` |
| `tipe data4.py` | Operator logika: `not`, `or`, `and`, `xor` |
| `operator aritmatika1.py` | `+ - * / % ** //` |
| `operator perbandingan1.py`, `operator perbandingan2.py` | `== != > < >= <=` |
| `inputdata1.py` | `input()` + konversi `int()` / `float()` |
| `inputdata2.py` | Studi kasus biodata siswa |
| `output1.py` – `output4.py` | Latihan percabangan (genap/ganjil, positif/negatif, terbesar, terkecil) |
| `percabangan1.py` | Nilai akhir & kelulusan |
| `percabangan2.py` | Denda keterlambatan pinjam buku |
| `percabangan3.py` | Diskon belanja bertingkat |
| `lingkaran.py` | Studi kasus rumus lingkaran, bola, tabung |
| `sub1.py` | Pembagian dan pembulatan `int()` |

---

## 1. Variabel

Variabel = tempat menyimpan data. Dibuat dengan `nama = nilai`.

```python
nama = "John Doe"
umur = 20
umur = "dua puluh satu"   # tipe data boleh berubah
```

Aturan penamaan:

| Contoh | Status |
|---|---|
| `nilai_y` | ✅ underscore |
| `juta10` | ✅ boleh ada angka, asal bukan di depan |
| `_inivariabel` | ✅ boleh diawali underscore |
| `10juta` | ❌ diawali angka |
| `nilai y` | ❌ ada spasi |

Assignment tidak menyalin nilai secara permanen — `b = a` menyalin nilai saat itu:

```python
a = 10
b = a      # b = 10
a = 7      # b tetap 10
```

---

## 2. Tipe Data

| Tipe | Contoh | `type()` |
|---|---|---|
| `int` | `11`, `-5`, `0` | `<class 'int'>` |
| `float` | `1.5`, `3.14` | `<class 'float'>` |
| `str` | `"ucup"`, `'a'` | `<class 'str'>` |
| `bool` | `True`, `False` | `<class 'bool'>` |
| `list` | `[1, 2, 3]` | `<class 'list'>` |
| `tuple` | `(10, 20)` | `<class 'tuple'>` |
| `set` | `{1, 2, 2, 3}` → `{1, 2, 3}` | `<class 'set'>` |
| `dict` | `{"nama": "Budi", "umur": 30}` | `<class 'dict'>` |

Cek tipe selalu pakai `type()`:

```python
print(type(11))        # <class 'int'>
print(type("11"))      # <class 'str'>
```

Bilangan basis lain (jarang keluar, tapi sering muncul di teori):

```python
print(bin(20))   # 0b10100
print(oct(21))   # 0o25
print(hex(43))   # 0x2b
```

**Poin ujian:** `"1234" == 1234` → `False`. String dan angka itu beda tipe.

---

## 3. Operator Aritmatika

| Operator | Nama | Contoh | Hasil |
|---|---|---|---|
| `+` | tambah | `13 + 2` | `15` |
| `-` | kurang | `10000 - 5000` | `5000` |
| `*` | kali | `15 * 8` | `120` |
| `/` | bagi | `16 / 4` | `4.0` (selalu float) |
| `%` | modulus (sisa bagi) | `14 % 5` | `4` |
| `**` | pangkat | `8 ** 2` | `64` |
| `//` | bagi bulat | `10 // 3` | `3` |

Perhatikan bedanya `/` dan `//`:

```python
print(10 / 3)    # 3.3333333333333335
print(10 // 3)   # 3
```

**Urutan operasi** (sama seperti matematika): `()` → `**` → `* / // %` → `+ -`

```python
hasil = (2 + 5) * 10 - 20 ** 2 % 4
# (7) * 10 - (400 % 4) = 70 - 0 = 70
```

---

## 4. Operator Perbandingan

Semua hasil perbandingan adalah **boolean** (`True` / `False`).

| Operator | Arti | `7 ... 10` |
|---|---|---|
| `==` | sama dengan | `False` |
| `!=` | tidak sama dengan | `True` |
| `>` | lebih besar | `False` |
| `<` | lebih kecil | `True` |
| `>=` | lebih besar / sama | `False` |
| `<=` | lebih kecil / sama | `True` |

**Kesalahan paling sering:** `=` untuk mengisi nilai, `==` untuk membandingkan.

```python
x = 7        # assignment
x == 7       # perbandingan → True
```

---

## 5. Operator Logika

| Operator | Aturan | Contoh |
|---|---|---|
| `not` | membalik nilai | `not True` → `False` |
| `or` | `True` kalau **salah satu** `True` | `False or True` → `True` |
| `and` | `True` kalau **keduanya** `True` | `True and False` → `False` |
| `^` (xor) | `True` kalau **hanya satu** `True` | `True ^ True` → `False` |

Tabel kebenaran:

| a | b | a or b | a and b | a ^ b |
|---|---|---|---|---|
| False | False | False | False | False |
| False | True | True | False | True |
| True | False | True | False | True |
| True | True | True | True | False |

---

## 6. Input

`input()` **selalu menghasilkan string**, walaupun yang diketik angka.

```python
data = input("Masukkan Data: ")
print(type(data))                    # <class 'str'>
```

Karena itu harus dikonversi kalau mau dihitung:

```python
angka = int(input("Bilangan bulat: "))        # ke int
desimal = float(input("Bilangan desimal: "))  # ke float
teks = str(input("Nama: "))                   # str (sebenarnya tidak perlu)
```

Kalau lupa konversi, ini yang terjadi:

```python
a = input("a: ")   # ketik 5
b = input("b: ")   # ketik 3
print(a + b)       # 53  ← digabung, bukan dijumlah
```

---

## 7. Output

```python
print("Nilai:", 10)          # beberapa argumen dipisah koma
print("Baris 1\nBaris 2")    # \n = baris baru
print("A", end="")           # tanpa baris baru
```

---

## 8. Percabangan

```python
if kondisi1:
    # dijalankan kalau kondisi1 True
elif kondisi2:
    # dijalankan kalau kondisi1 False dan kondisi2 True
else:
    # dijalankan kalau semua kondisi False
```

Contoh genap/ganjil — pakai modulus:

```python
bil = int(input("Masukkan bil: "))
if bil % 2 == 0:
    print(bil, "adalah bilangan genap")
else:
    print(bil, "adalah bilangan ganjil")
```

Contoh bertingkat (diskon belanja):

```python
if belanja > 75000:
    diskon = 0.4 * belanja
elif belanja > 50000:
    diskon = 0.3 * belanja
elif belanja > 30000:
    diskon = 0.2 * belanja
else:
    diskon = 0          # wajib diisi, kalau tidak NameError
total = belanja - diskon
```

**Poin ujian:**

- Urutan `elif` penting. Kalau `> 30000` ditaruh paling atas, yang belanja 100000 cuma dapat 20%.
- Indentasi (4 spasi) adalah bagian dari sintaks. Salah indentasi = `IndentationError`.
- `else` tidak wajib, `elif` boleh lebih dari satu.

---

## 9. Ringkasan Kesalahan Umum

| Kode | Masalah | Seharusnya |
|---|---|---|
| `kel = 3.14 / diameter` | keliling = π × d, bukan dibagi | `3.14 * diameter` |
| `print("Volume Tabung:", tinggitabung)` | yang dicetak tinggi, bukan volume | `volumetabung` |
| `diskon` dipakai di luar `else` tanpa nilai | `NameError` saat belanja ≤ 30000 | `diskon = 0` di `else` |
| `input()` langsung dijumlah | hasilnya penggabungan string | `int(input(...))` |
| `=` di dalam `if` | `SyntaxError` | `==` |

---

## 10. Latihan Ujian

1. Buat program yang minta 3 nilai, lalu tampilkan rata-ratanya.
2. Minta sebuah angka, tampilkan `"genap"` kalau habis dibagi 2, `"ganjil"` kalau tidak.
3. Minta nilai 0–100, lalu konversi ke huruf: A ≥ 80, B ≥ 70, C ≥ 60, D < 60.
4. Hitung luas dan keliling lingkaran dari input diameter (π = 3.14).
5. Minta umur. Kategori: anak < 12, remaja 12–17, dewasa ≥ 18.

Kunci nomor 3:

```python
nilai = int(input("Nilai: "))
if nilai >= 80:
    huruf = "A"
elif nilai >= 70:
    huruf = "B"
elif nilai >= 60:
    huruf = "C"
else:
    huruf = "D"
print("Nilai huruf:", huruf)
```

Kunci nomor 4:

```python
d = float(input("Diameter: "))
r = d / 2
print("Luas:", 3.14 * r * r)
print("Keliling:", 3.14 * d)
```
