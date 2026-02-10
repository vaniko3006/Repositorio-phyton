# 61. Multiplicación rusa
multiplicador = int(input("Multiplicador: "))
multiplicando = int(input("Multiplicando: "))

resultado = 0
m1 = multiplicador
m2 = multiplicando

print("\nProceso de multiplicación rusa:")
while m1 >= 1:
    print(f"{m1:3}  {m2:3}")
    if m1 % 2 == 1:  # multiplicador impar
        resultado += m2
    m1 = m1 // 2
    m2 = m2 * 2

print("Resultado:", resultado)
