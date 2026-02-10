# 74. Producción semanal por obrero
num_obreros = int(input("Número de obreros: "))
limite = int(input("Límite de producción semanal: "))

total_produccion = 0
mayor_produccion = 0
obr_mas = ""
cont_superaron = 0

for i in range(num_obreros):
    print(f"\nObrero {i+1}")
    nombre = input("Nombre: ")
    produccion = 0
    for d in range(6):  # Lunes a sábado
        produccion += int(input(f"Producción día {d+1}: "))
    
    total_produccion += produccion
    if produccion > mayor_produccion:
        mayor_produccion = produccion
        obr_mas = nombre
    if produccion >= limite:
        cont_superaron += 1

    print(f"Obrero: {nombre}, total producido: {produccion}, % del límite: {produccion/limite*100:.2f}%")

print(f"Porcentaje de obreros que superaron límite: {cont_superaron/num_obreros*100:.2f}%")
print(f"Obrero que más produjo: {obr_mas}, cantidad: {mayor_produccion}")
print(f"Promedio de producción semanal: {total_produccion/num_obreros:.2f}")
