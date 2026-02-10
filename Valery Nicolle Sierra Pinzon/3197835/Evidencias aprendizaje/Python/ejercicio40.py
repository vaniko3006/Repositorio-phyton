lectura_anterior = float(input("Ingrese la lectura anterior: "))
lectura_actual = float(input("Ingrese la lectura actual: "))

consumo = lectura_actual - lectura_anterior

if consumo <= 100:
    costo = consumo * 2.622
elif consumo <= 300:
    costo = consumo * 79.78
elif consumo <= 500:
    costo = consumo * 89.52
else:
    costo = consumo * 97.95

print("Consumo:", consumo, "Kwh")
print("Monto a pagar:", costo, "Bs.")
