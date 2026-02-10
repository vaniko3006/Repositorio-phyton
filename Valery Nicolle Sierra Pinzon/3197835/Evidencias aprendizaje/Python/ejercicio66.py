# 66. Cálculo de tarifas de equipaje
num_vuelos = int(input("Número de vuelos del día: "))

for v in range(num_vuelos):
    print(f"\nVuelo {v+1}")
    num_pasajeros = int(input("Número de pasajeros: "))
    total_vuelo = 0

    for p in range(num_pasajeros):
        print(f"\nPasajero {p+1}")
        cod_abordo = input("Código a bordo: ")
        nombre = input("Nombre: ")
        num_maletas = int(input("Número de maletas: "))
        total_pasajero = 0
        mayor_peso = 0
        cod_mayor_peso = ""

        for m in range(num_maletas):
            cod_maleta = input(f"Código maleta {m+1}: ")
            peso = float(input("Peso (kg): "))

            # Calcular tarifa
            if peso <= 3:
                tarifa = 0
            elif peso <= 6:
                tarifa = 600
            elif peso <= 9:
                tarifa = 1200
            elif peso <= 12:
                tarifa = 1500
            elif peso <= 15:
                tarifa = 2000
            else:
                tarifa = 2500

            total_pasajero += tarifa
            total_vuelo += tarifa

            if peso > mayor_peso:
                mayor_peso = peso
                cod_mayor_peso = cod_maleta

        print(f"Pasajero: {nombre}, total kg a pagar: {total_pasajero}, maleta más pesada: {cod_mayor_peso}")

    print(f"Total a pagar por vuelo {v+1}: {total_vuelo}")
