edad = float(input("Ingrese la edad en años (use decimales si es bebé): "))
sexo = input("Ingrese el sexo (M/F): ")
hemoglobina = float(input("Ingrese el nivel de hemoglobina: "))

if edad <= (1/12):
    minimo = 13
    maximo = 26
elif edad <= 0.5:
    minimo = 10
    maximo = 18
elif edad <= 1:
    minimo = 11
    maximo = 15
elif edad <= 5:
    minimo = 11.5
    maximo = 15
elif edad <= 10:
    minimo = 12.6
    maximo = 15.5
elif edad <= 15:
    minimo = 13
    maximo = 15.5
else:
    if sexo == "F":
        minimo = 12
        maximo = 16
    else:
        minimo = 14
        maximo = 18

if hemoglobina < minimo or hemoglobina > maximo:
    print("Resultado: Positivo para anemia.")
else:
    print("Resultado: Negativo para anemia.")
