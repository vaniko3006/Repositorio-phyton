# 56. División por restas sucesivas
a = int(input("Dividendo: "))
b = int(input("Divisor: "))

cociente = 0
resto = a

while resto >= b:
    resto -= b
    cociente += 1

print("Cociente:", cociente)
print("Resto:", resto)
