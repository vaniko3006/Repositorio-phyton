# 53. Nómina semanal
total_ven = {1:0, 2:0, 3:0}
total_ext_impar = 0
suma_edades = 0
total_sueldo = 0
M = int(input("Cantidad de empleados: "))

for i in range(M):
    nombre = input("Nombre: ")
    nacionalidad = input("Nacionalidad (V/E): ").upper()
    edad = int(input("Edad: "))
    tipo = int(input("Tipo de empleado (1,2,3): "))
    horas = int(input("Horas trabajadas: "))

    if tipo == 1:
        sueldo = 5000 * horas
    elif tipo == 2:
        sueldo = 10000 * horas
    else:
        sueldo = 15000 * horas

    # Seguro social
    seguro = 0
    if sueldo > 100000:
        seguro = sueldo * 0.03

    total_sueldo += sueldo
    suma_edades += edad

    if nacionalidad == "V":
        total_ven[tipo] += sueldo
    elif nacionalidad == "E" and edad % 2 == 1:
        total_ext_impar += sueldo

print("Total venezolanos por tipo:", total_ven)
print("Total extranjeros con edad impar:", total_ext_impar)
print("Promedio de edad:", suma_edades/M)
print("Total general a pagar:", total_sueldo)
