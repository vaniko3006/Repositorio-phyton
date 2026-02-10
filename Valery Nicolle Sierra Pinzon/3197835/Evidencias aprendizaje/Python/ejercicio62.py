# 62. Empresas: porcentaje y promedio
num_empresas = int(input("Número de empresas: "))

total_empresas = num_empresas
agricola = 0
minera_sur = 0
minera_total = 0
trabajadores_actividad = {1:0, 2:0, 3:0, 4:0, 5:0}
conteo_actividad = {1:0, 2:0, 3:0, 4:0, 5:0}
industrial_localizacion = {1:0, 2:0, 3:0, 4:0}  # n,s,e,o

for i in range(num_empresas):
    print(f"\nEmpresa {i+1}")
    actividad = int(input("Actividad (1=Agrícola,2=Industrial,3=Minera,4=Pesquera,5=Otra): "))
    localizacion = int(input("Localización (1=Norte,2=Sur,3=Este,4=Oeste): "))
    trabajadores = int(input("Número de trabajadores: "))

    if actividad == 1:
        agricola += 1
    if actividad == 3:
        minera_total += 1
        if localizacion == 2:
            minera_sur += 1

    trabajadores_actividad[actividad] += trabajadores
    conteo_actividad[actividad] += 1

    if actividad == 2:
        industrial_localizacion[localizacion] += 1

# Resultados
print("\nResultados 62:")
print("Porcentaje de empresas agrícolas:", (agricola/total_empresas)*100)

porc_minera_sur = (minera_sur/minera_total*100) if minera_total>0 else 0
print("Porcentaje de empresas mineras del sur respecto a total mineras:", porc_minera_sur)

for act in trabajadores_actividad:
    if conteo_actividad[act] > 0:
        promedio = trabajadores_actividad[act]/conteo_actividad[act]
        print(f"Promedio de trabajadores actividad {act}: {promedio:.2f}")

mayor_local_industrial = max(industrial_localizacion, key=industrial_localizacion.get)
print("Localización con más empresas industriales:", mayor_local_industrial)
