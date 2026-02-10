# Resolver sistema de ecuaciones lineales

a = float(input("Ingrese a: "))
b = float(input("Ingrese b: "))
c = float(input("Ingrese c: "))
d = float(input("Ingrese d: "))
e = float(input("Ingrese e: "))
f = float(input("Ingrese f: "))

denominador = (a * e) - (b * d)

x = (c * e - b * f) / denominador
y = (a * f - c * d) / denominador

print("Valor de X:", x)
print("Valor de Y:", y)
