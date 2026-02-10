# Calcular promedios de Matemática, Física y Química

# Matemática
mat_exam = float(input("Nota examen Matemática: "))
mat_t1 = float(input("Tarea 1 Matemática: "))
mat_t2 = float(input("Tarea 2 Matemática: "))
mat_t3 = float(input("Tarea 3 Matemática: "))
prom_mat = mat_exam * 0.9 + ((mat_t1 + mat_t2 + mat_t3) / 3) * 0.1

# Física
fis_exam = float(input("Nota examen Física: "))
fis_t1 = float(input("Tarea 1 Física: "))
fis_t2 = float(input("Tarea 2 Física: "))
prom_fis = fis_exam * 0.8 + ((fis_t1 + fis_t2) / 2) * 0.2

# Química
qui_exam = float(input("Nota examen Química: "))
qui_t1 = float(input("Tarea 1 Química: "))
qui_t2 = float(input("Tarea 2 Química: "))
qui_t3 = float(input("Tarea 3 Química: "))
prom_qui = qui_exam * 0.85 + ((qui_t1 + qui_t2 + qui_t3) / 3) * 0.15

promedio_general = (prom_mat + prom_fis + prom_qui) / 3

print("Promedio Matemática:", prom_mat)
print("Promedio Física:", prom_fis)
print("Promedio Química:", prom_qui)
print("Promedio general:", promedio_general)
