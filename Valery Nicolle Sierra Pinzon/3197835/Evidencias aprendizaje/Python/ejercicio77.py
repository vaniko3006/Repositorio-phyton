# 77. Población de 5 estados
num_estados = 5
total_pais = 0
estado_mayor = estado_menor = ""
pobl_mayor = 0
pobl_menor = float('inf')

for i in range(num_estados):
    nombre = input(f"\nEstado {i+1} nombre: ")
    m = int(input("Número de municipios: "))
    suma_estado = 0
    for j in range(m):
        hab = int(input(f"Habitantes municipio {j+1}: "))
        suma_estado += hab
    print(f"Población total estado {nombre}: {suma_estado}")
    total_pais += suma_estado
    if suma_estado > pobl_mayor:
        pobl_mayor = suma_estado
        estado_mayor = nombre
    if suma_estado < pobl_menor:
        pobl_menor = suma_estado
        estado_menor = nombre

print(f"\nEstado con mayor población: {estado_mayor} ({pobl_mayor})")
print(f"Estado con menor población: {estado_menor} ({pobl_menor})")
print(f"Porcentaje total de 5 estados respecto al país: {total_pais/total_pais*100:.2f}%")
print(f"Promedio de habitantes por estado: {total_pais/num_estados:.2f}")
