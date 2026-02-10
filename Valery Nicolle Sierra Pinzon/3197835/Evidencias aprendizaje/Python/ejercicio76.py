# 76. Promedio de grupos y alumnos
g = int(input("Número de grupos: "))
prom_total = 0

for i in range(g):
    print(f"\nGrupo {i+1}")
    n = int(input("Número de alumnos en el grupo: "))
    suma_grupo = 0

    for j in range(n):
        print(f"\nAlumno {j+1}")
        m = int(input("Número de materias: "))
        suma_alumno = 0

        for k in range(m):
            cal1 = float(input("Calificación 1: "))
            cal2 = float(input("Calificación 2: "))
            cal3 = float(input("Calificación 3: "))
            promedio_materia = (cal1 + cal2 + cal3) / 3
            suma_alumno += promedio_materia

        promedio_alumno = suma_alumno / m
        print(f"Promedio alumno {j+1}: {promedio_alumno:.2f}")
        suma_grupo += promedio_alumno

    promedio_grupo = suma_grupo / n
    print(f"Promedio grupo {i+1}: {promedio_grupo:.2f}")
    prom_total += promedio_grupo

promedio_total = prom_total / g
print(f"\nPromedio general de todos los grupos: {promedio_total:.2f}")
