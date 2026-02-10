# 68. Tres primeros números perfectos
encontrados = 0
num = 2

while encontrados < 3:
    suma_div = 0
    for i in range(1, num):
        if num % i == 0:
            suma_div += i
    if suma_div == num:
        print("Número perfecto:", num)
        encontrados += 1
    num += 1
