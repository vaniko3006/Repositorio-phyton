# 54. Promedio cuestionarios
promedios = []
NT = 23
n = 64  # cantidad de cuestionarios
porbajo3 = 0
poralto4 = 0

for i in range(n):
    PT = 0
    print(f"Cuestionario {i+1}:")
    for j in range(NT):
        PT += int(input(f"Respuesta {j+1} (1-5): "))
    prom = PT / NT
    promedios.append(prom)
    if prom < 3:
        porbajo3 += 1
    if prom > 4:
        poralto4 += 1

promedio_general = sum(promedios)/n
promedio_max = max(promedios)
indice_max = promedios.index(promedio_max) + 1
promedio_min = min(promedios)
indice_min = promedios.index(promedio_min) + 1
porcentaje_bajo3_vs_alto4 = (porbajo3 / poralto4 * 100) if poralto4 > 0 else 0
porcentaje_45_5 = sum(1 for p in promedios if 4.5 <= p <= 5)/n*100

print("Promedio general:", promedio_general)
print("Promedio más alto:", promedio_max, "Cuestionario:", indice_max)
print("Promedio más bajo:", promedio_min, "Cuestionario:", indice_min)
print("Porcentaje <3 vs >4:", porcentaje_bajo3_vs_alto4)
print("Porcentaje entre 4.5 y 5:", porcentaje_45_5)
