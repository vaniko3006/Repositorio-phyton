P = float(input("Ingrese el precio de contado (P): "))
T = float(input("Ingrese el valor de cada cuota (T): "))

total_cuotas = 12 * T
recargo = total_cuotas - P
porcentaje = (recargo * 100) / P

print("El porcentaje de recargo es:", porcentaje, "%")
