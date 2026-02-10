A = float(input("Ingrese A: "))
B = float(input("Ingrese B: "))
C = float(input("Ingrese C: "))

D = (B ** 2) - (4 * A * C)

if D == 0:
    X = -B / (2 * A)
    print("Tiene una sola solución:")
    print("X =", X)
elif D > 0:
    X1 = (-B + (D ** 0.5)) / (2 * A)
    X2 = (-B - (D ** 0.5)) / (2 * A)
    print("Tiene dos soluciones:")
    print("X1 =", X1)
    print("X2 =", X2)
else:
    print("No tiene soluciones reales.")
