# Calcular salario neto con descuento del 20%

horas = float(input("Ingrese las horas trabajadas: "))
precio_hora = float(input("Ingrese el precio por hora: "))

sueldo_base = horas * precio_hora
descuento = sueldo_base * 0.20
salario_neto = sueldo_base - descuento

print("Salario neto:", salario_neto)
