capital = float(input("Ingrese su capital actual: "))

if capital < 0:
    prestamo = 10000 - capital
elif capital < 20000:
    prestamo = 20000 - capital
else:
    prestamo = 0

presupuesto = capital + prestamo

equipo = 5000
mobiliario = 2000
resto = presupuesto - equipo - mobiliario

insumos = resto / 2
incentivos = resto / 2

print("Presupuesto total:", presupuesto)
print("Insumos:", insumos)
print("Incentivos:", incentivos)

if prestamo > 0:
    print("Cantidad pedida al banco:", prestamo)
