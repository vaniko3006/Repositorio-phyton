A = float(input("Ingrese el lado A: "))
B = float(input("Ingrese el lado B: "))
C = float(input("Ingrese el lado C: "))

if A + B > C and A + C > B and B + C > A:
    if A == B and B == C:
        tipo = "Equilátero"
    elif A == B or A == C or B == C:
        tipo = "Isósceles"
    else:
        tipo = "Escaleno"

    S = (A + B + C) / 2
    area = (S * (S - A) * (S - B) * (S - C)) ** 0.5

    print("Es un triángulo", tipo)
    print("Área:", area)
else:
    print("No forman un triángulo.")
