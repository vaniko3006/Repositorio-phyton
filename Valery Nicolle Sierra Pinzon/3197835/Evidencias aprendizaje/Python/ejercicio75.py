# 75. Control de peso
num_personas = 5

for i in range(num_personas):
    print(f"\nPersona {i+1}")
    peso_anterior = float(input("Peso anterior: "))
    suma_pesos = 0
    for b in range(10):
        peso = float(input(f"Peso báscula {b+1}: "))
        suma_pesos += peso
    promedio = suma_pesos / 10
    diferencia = promedio - peso_anterior
    if diferencia > 0:
        print(f"SUBIÓ {diferencia:.2f} kg")
    else:
        print(f"BAJÓ {abs(diferencia):.2f} kg")
