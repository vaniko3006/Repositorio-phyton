P = int(input("Ingrese P: "))
Q = int(input("Ingrese Q: "))

valor = (P ** 3) + (Q ** 4) - 2 * (P ** 2)

if valor > 680:
    print("Se cumple la condición.")
    print("P =", P)
    print("Q =", Q)
else:
    print("No se cumple la condición.")
