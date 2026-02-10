# 63. Encuesta alumnos
num_alumnos = int(input("Número de alumnos: "))

suma_edad_muj = suma_edad_hom = 0
cont_muj = cont_hom = 0
estado_civil = {}
especialidad = {}
muj_adultas = 0
hom_jovenes = 0
hom_solteros = 0
muj_solteras = 0

for i in range(num_alumnos):
    print(f"\nAlumno {i+1}")
    edad = int(input("Edad: "))
    sexo = input("Sexo (M/F): ").upper()
    estado = input("Estado civil: ").lower()
    espec = input("Especialidad: ").lower()

    # Promedios y conteo
    if sexo == "F":
        suma_edad_muj += edad
        cont_muj += 1
        if edad > 21:
            muj_adultas += 1
        if estado == "soltera":
            muj_solteras += 1
    else:
        suma_edad_hom += edad
        cont_hom += 1
        if 17 < edad < 21:
            hom_jovenes += 1
        if estado == "soltero":
            hom_solteros += 1

    estado_civil[estado] = estado_civil.get(estado,0) + 1
    especialidad[espec] = especialidad.get(espec,0) + 1

total_personas = num_alumnos

print("\nResultados 63:")
print("Promedio edad mujeres:", suma_edad_muj/cont_muj if cont_muj>0 else 0)
print("Promedio edad hombres:", suma_edad_hom/cont_hom if cont_hom>0 else 0)
print("Cantidad mujeres:", cont_muj, "Cantidad hombres:", cont_hom)

print("Porcentaje por estado civil:")
for e in estado_civil:
    print(f"{e}: {(estado_civil[e]/total_personas*100):.2f}%")

print("Cantidad y porcentaje por especialidad:")
for e in especialidad:
    print(f"{e}: {especialidad[e]} personas, {(especialidad[e]/total_personas*100):.2f}%")

print("Porcentaje mujeres adultas:", (muj_adultas/cont_muj*100) if cont_muj>0 else 0)
print("Porcentaje hombres jóvenes:", (hom_jovenes/cont_hom*100) if cont_hom>0 else 0)
print("Hombres solteros:", hom_solteros)
print("Mujeres solteras:", muj_solteras)
