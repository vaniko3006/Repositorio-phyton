nombre = input("Ingrese el nombre del cliente: ")
monto = float(input("Ingrese el monto de la compra: "))

if monto < 500:
    descuento = 0
elif monto <= 1000:
    descuento = monto * 0.05
elif monto <= 7000:
    descuento = monto * 0.11
elif monto <= 15000:
    descuento = monto * 0.18
else:
    descuento = monto * 0.25

total_pagar = monto - descuento

print("Cliente:", nombre)
print("Monto de la compra:", monto)
print("Descuento recibido:", descuento)
print("Monto a pagar:", total_pagar)
