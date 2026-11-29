a = int(input("Masukkan bil-1 : "))
b = int(input("Masukkan bil-2 : "))
c = int(input("Masukkan bil-3 : "))

if a == b == c :
    print("Ketiga nilai sama yaitu",a)
elif a == b and a < c :
    print("Nilai bil-1 dan bil-2 adalah terkecil yaitu",a)
elif a == c and a < b :
    print("Nilai bil-1 dan bil-3 adalah terkecil yaitu",a)
elif b == c and b < a :
    print("Nilai bil-2 dan bil-3 adalah terkecil yaitu",b)
else :
    terkecil = min(a,b,c)
    if a < b and a < c :
        print("Nilai bil-1 yang terkecil yaitu",a)
    elif b < a and b < c :
        print("Nilai bil-2 yang terkecil yaitu",b)
    else :
        print("Nilai bil-3 yang terkecil yaitu",c)