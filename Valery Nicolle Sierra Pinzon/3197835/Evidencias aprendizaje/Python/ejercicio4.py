# Calcular el precio final con descuento

total_compra = float(input("Ingrese el total de la compra: "))

descuento = total_compra * 0.15
precio_final = total_compra - descuento

print("Descuento aplicado:", descuento)
print("Total a pagar:", precio_final)