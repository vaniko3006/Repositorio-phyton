# 65. Sueldo neto
num_trabajadores = int(input("Número de trabajadores: "))

for i in range(num_trabajadores):
    print(f"\nTrabajador {i+1}")
    nombre = input("Nombre: ")
    cedula = input("Cédula: ")
    tipo = input("Tipo (obrero/administrativo/ejecutivo): ").lower()
    hijos = int(input("Número de hijos: "))
    asistencia = float(input("Porcentaje de asistencia (0-100): "))

    if tipo == "obrero":
        sueldo = 100000
    elif tipo == "administrativo":
        sueldo = 165500
    else:
        sueldo = 250000

    aporte_hijos = min(hijos,5) * 0.1 * sueldo
    aporte_asistencia = 0.05*sueldo if asistencia > 95 else 0
    deduccion_caja = 0.1*sueldo
    deduccion_seguro = 0.02*sueldo

    sueldo_neto = sueldo + aporte_hijos + aporte_asistencia - deduccion_caja - deduccion_seguro

    print("Nombre:", nombre)
    print("Cédula:", cedula)
    print("Sueldo básico:", sueldo)
    print("Aporte caja de ahorros:", deduccion_caja)
    print("Seguro social:", deduccion_seguro)
    print("Sueldo neto:", sueldo_neto)
