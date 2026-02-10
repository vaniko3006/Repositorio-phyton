# Calcular el monto a pagar por gasolina

galones = float(input("Cantidad de galones surtidos: "))

litros = galones * 3.785
precio_litro = 100

total_pagar = litros * precio_litro

print("Litros surtidos:", litros)
print("Total a pagar:", total_pagar, "Bolívares")
