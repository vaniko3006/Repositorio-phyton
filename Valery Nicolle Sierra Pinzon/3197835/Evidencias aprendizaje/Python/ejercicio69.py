# 69. Números amigos
encontrados = 0
num = 2

while encontrados < 2:
    suma_div_a = sum([i for i in range(1,num) if num % i == 0])
    suma_div_b = sum([i for i in range(1,suma_div_a) if suma_div_a % i == 0])
    if suma_div_b == num and num < suma_div_a:
        print("Pareja de amigos:", num, suma_div_a)
        encontrados += 1
    num += 1
