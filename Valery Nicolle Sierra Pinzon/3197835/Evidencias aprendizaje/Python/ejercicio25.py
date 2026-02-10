sueldo = float(input("Ingrese el sueldo del trabajador: "))

if sueldo < 40000:
    nuevo_sueldo = sueldo * 1.15
else:
    nuevo_sueldo = sueldo * 1.12

print("El nuevo sueldo es:", nuevo_sueldo)
