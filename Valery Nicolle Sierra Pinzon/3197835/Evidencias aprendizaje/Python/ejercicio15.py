# Calcular monto a pagar por consumo eléctrico

lectura_anterior = float(input("Lectura anterior: "))
lectura_actual = float(input("Lectura actual: "))
costo_kwh = float(input("Costo por kilovatio: "))

consumo = lectura_actual - lectura_anterior
total_pagar = consumo * costo_kwh

print("Consumo:", consumo)
print("Monto a pagar:", total_pagar)
