X = float(input("Ingrese la cantidad de naranjas (X): "))
Y = float(input("Ingrese el precio por docena (Y): "))
K = float(input("Ingrese el total obtenido al vender (K): "))

docenas = X / 12
costo = docenas * Y
ganancia = K - costo
porcentaje = (ganancia * 100) / costo

print("El porcentaje de ganancia es:", porcentaje, "%")

# X = 48000
# Y = 6
# K = 42000
# Resultado → 75 %
