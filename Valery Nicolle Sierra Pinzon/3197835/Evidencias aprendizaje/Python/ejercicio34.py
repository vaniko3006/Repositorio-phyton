categoria = int(input("Ingrese la categoría (1 a 4): "))
sueldo = float(input("Ingrese el sueldo: "))

if categoria == 1:
    aumento = sueldo * 0.15
elif categoria == 2:
    aumento = sueldo * 0.10
elif categoria == 3:
    aumento = sueldo * 0.08
elif categoria == 4:
    aumento = sueldo * 0.07
else:
    aumento = 0
    print("Categoría inválida")

nuevo_sueldo = sueldo + aumento

print("Categoría:", categoria)
print("Nuevo sueldo:", nuevo_sueldo)
