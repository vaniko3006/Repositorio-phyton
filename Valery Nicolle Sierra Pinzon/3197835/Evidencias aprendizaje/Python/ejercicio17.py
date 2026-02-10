# Calcular porcentaje de descuento aplicado

precio_pvp = float(input("Precio de venta al público: "))
precio_pagado = float(input("Precio final pagado: "))

descuento = precio_pvp - precio_pagado
porcentaje = (descuento / precio_pvp) * 100

print("Porcentaje de descuento:", porcentaje, "%")
