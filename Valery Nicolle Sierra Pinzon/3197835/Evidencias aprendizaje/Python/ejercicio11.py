# Calcular asignaciones, deducciones y sueldo neto de un trabajador

nombre = input("Ingrese el nombre del trabajador: ")

horas_normales = float(input("Horas normales trabajadas: "))
pago_hora = float(input("Pago por hora normal: "))
horas_extras = float(input("Horas extras trabajadas: "))
hijos = int(input("Cantidad de hijos: "))

# Sueldo base
sueldo_base = horas_normales * pago_hora

# Pago de horas extras (25% más)
pago_hora_extra = pago_hora * 1.25
total_extras = horas_extras * pago_hora_extra

# Deducciones
paro_forzoso = sueldo_base * 0.05
politica_habitacional = sueldo_base * 0.02
caja_ahorro = sueldo_base * 0.07
total_deducciones = paro_forzoso + politica_habitacional + caja_ahorro

# Asignaciones
asig_academica = 25000
asig_hijos = hijos * 17300
prima_hogar = 18000
total_asignaciones = asig_academica + asig_hijos + prima_hogar

# Sueldo neto
sueldo_neto = sueldo_base + total_extras + total_asignaciones - total_deducciones

print("Trabajador:", nombre)
print("Total asignaciones:", total_asignaciones)
print("Total deducciones:", total_deducciones)
print("Sueldo neto:", sueldo_neto)
