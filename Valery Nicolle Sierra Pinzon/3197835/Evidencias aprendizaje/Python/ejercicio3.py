# Calcular comisiones y sueldo total total de un vendedor 

sueldo_base = float(input("Ingrese el sueldo base: "))

venta1 = float(input("Ingrese el valor de la venta 1: "))
venta2 = float(input("Ingrese el valor de la venta 2: "))
venta3 = float(input("Ingrese el valor de la venta 3: "))

total_ventas = venta1 + venta2 + venta3
comisiones = total_ventas * 0.10
sueldo_total = sueldo_base + comisiones

print("Total en comisiones:", comisiones)
print("Sueldo total:", sueldo_total)