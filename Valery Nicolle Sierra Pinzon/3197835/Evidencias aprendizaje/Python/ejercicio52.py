# 52. Promedio de peso por categoría
suma_nino = suma_joven = suma_adulto = suma_viejo = 0
cont_nino = cont_joven = cont_adulto = cont_viejo = 0

for i in range(100):
    edad = int(input("Edad de la persona: "))
    peso = float(input("Peso de la persona: "))
    
    if edad <= 12:
        suma_nino += peso
        cont_nino += 1
    elif edad <= 25:
        suma_joven += peso
        cont_joven += 1
    elif edad <= 60:
        suma_adulto += peso
        cont_adulto += 1
    else:
        suma_viejo += peso
        cont_viejo += 1

print("Promedio niños:", suma_nino/cont_nino if cont_nino>0 else 0)
print("Promedio jóvenes:", suma_joven/cont_joven if cont_joven>0 else 0)
print("Promedio adultos:", suma_adulto/cont_adulto if cont_adulto>0 else 0)
print("Promedio viejos:", suma_viejo/cont_viejo if cont_viejo>0 else 0)
