A = int(input("Ingrese el dígito A: "))
B = int(input("Ingrese el dígito B: "))
C = int(input("Ingrese el dígito C: "))
D = int(input("Ingrese el dígito D: "))

N = A * 1000 + B * 100 + C * 10 + D

resto = N % 100

if resto >= 50:
    redondeado = N + (100 - resto)
else:
    redondeado = N - resto

print("Número original:", N)
print("Número redondeado:", redondeado)
