ventas1 = float(input("Ventas del departamento 1: "))
ventas2 = float(input("Ventas del departamento 2: "))
ventas3 = float(input("Ventas del departamento 3: "))
salario = float(input("Salario mensual de cada vendedor: "))

total_ventas = ventas1 + ventas2 + ventas3

pago1 = salario
pago2 = salario
pago3 = salario

if ventas1 > total_ventas * 0.33:
    pago1 = salario * 1.20

if ventas2 > total_ventas * 0.33:
    pago2 = salario * 1.20

if ventas3 > total_ventas * 0.33:
    pago3 = salario * 1.20

print("Pago departamento 1:", pago1)
print("Pago departamento 2:", pago2)
print("Pago departamento 3:", pago3)
