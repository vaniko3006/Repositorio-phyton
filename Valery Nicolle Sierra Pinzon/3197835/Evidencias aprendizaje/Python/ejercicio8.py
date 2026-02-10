# Calcular el área de un triángulo con la fórmula de Herón

import math

a = float(input("Ingrese el lado a: "))
b = float(input("Ingrese el lado b: "))
c = float(input("Ingrese el lado c: "))

p = (a + b + c) / 2
area = math.sqrt(p * (p - a) * (p - b) * (p - c))

print("El área del triángulo es:", area)
