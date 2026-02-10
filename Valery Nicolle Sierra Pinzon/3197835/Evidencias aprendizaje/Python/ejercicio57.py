# 57. Raíz cuadrada por Herón
N = float(input("Número positivo: "))
while N <= 0:
    N = float(input("Ingrese número positivo: "))

X = 0.1
while True:
    RN = (X + N/X)/2
    if abs(RN - X) < 0.000001:
        break
    X = RN

print("Raíz cuadrada aproximada:", RN)
