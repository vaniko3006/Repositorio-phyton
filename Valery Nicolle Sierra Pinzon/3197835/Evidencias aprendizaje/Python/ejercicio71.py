# 71. Estadísticas de huérfanos
num_niños = int(input("Número de niños: "))

tachira = 0
distrito = 0
grupo1 = grupo2 = grupo3 = grupo4 = 0
niños = niñas = 0

for i in range(num_niños):
    print(f"\nNiño {i+1}")
    sexo = input("Sexo (M/F): ").upper()
    edad = int(input("Edad: "))
    orfanatorio = input("Orfanatorio: ")
    estado = input("Estado: ").lower()

    if estado == "táchira":
        tachira += 1
    if estado == "distrito capital":
        distrito += 1

    if edad < 1:
        grupo1 += 1
    elif 1 <= edad <= 3:
        grupo2 += 1
    elif 4 <= edad <= 6:
        grupo3 += 1
    else:
        grupo4 += 1

    if sexo == "M":
        niños += 1
    else:
        niñas += 1

total = num_niños
print("\nResultados 71:")
print("Porcentaje Táchira:", (tachira/total*100))
print("Porcentaje Distrito Capital:", (distrito/total*100))
print("Grupo 1 (<1):", grupo1)
print("Grupo 2 (1-3):", grupo2)
print("Grupo 3 (4-6):", grupo3)
print("Grupo 4 (>6):", grupo4)
print("Niños:", niños, "Niñas:", niñas)
print("Porcentaje niños:", (niños/total*100))
print("Porcentaje niñas:", (niñas/total*100))
