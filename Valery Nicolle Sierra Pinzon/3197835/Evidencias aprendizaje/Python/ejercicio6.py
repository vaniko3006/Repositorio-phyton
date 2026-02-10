# Ejercicio 6
# Calcular porcentaje de hombres y mujeres

hombres = int(input("Ingrese la cantidad de hombres: "))
mujeres = int(input("Ingrese la cantidad de mujeres: "))

total = hombres + mujeres

porc_hombres = (hombres / total) * 100
porc_mujeres = (mujeres / total) * 100

print("Porcentaje de hombres:", porc_hombres, "%")
print("Porcentaje de mujeres:", porc_mujeres, "%")
