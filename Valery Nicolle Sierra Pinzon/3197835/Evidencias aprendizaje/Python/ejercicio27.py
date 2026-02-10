valor1 = float(input("Ingrese el valor 1: "))
valor2 = float(input("Ingrese el valor 2: "))
area_dada = float(input("Ingrese el área: "))

area_triangulo = (valor1 * valor2) / 2
area_circulo = 3.1416 * (valor1 ** 2)
area_rectangulo = valor1 * valor2

if area_dada == area_triangulo:
    print("Es un triángulo.")
elif area_dada == area_circulo:
    print("Es un círculo.")
elif area_dada == area_rectangulo:
    print("Es un rectángulo.")
else:
    print("No corresponde a ninguna figura.")
