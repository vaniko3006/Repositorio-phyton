# Calcular piezas fabricadas y desperdicio

area_lamina = 4 * 1.5
area_pieza = 0.5

piezas = area_lamina // area_pieza
desperdicio = area_lamina - (piezas * area_pieza)

print("Piezas fabricadas:", piezas)
print("Desperdicio:", desperdicio)
