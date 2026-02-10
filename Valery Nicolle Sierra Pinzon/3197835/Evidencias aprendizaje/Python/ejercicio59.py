# 59. Notas de alumnos
alumnos = int(input("Número de alumnos: "))

nota_prog_total = 0
menor_prog = 100
aprob_todas = 0
no_ingles = 0
repro_mat = 0

for i in range(alumnos):
    mat = float(input("Nota Matemática: "))
    prog = float(input("Nota Programación: "))
    ing = input("Nota Inglés (si no presentó, dejar vacío): ")

    nota_prog_total += prog
    if prog < menor_prog:
        menor_prog = prog

    if mat >= 3 and prog >= 3 and ing != "" and float(ing) >= 3:
        aprob_todas += 1

    if ing == "":
        no_ingles += 1

    if mat < 3:
        repro_mat += 1

promedio_prog = nota_prog_total/alumnos
porc_no_ingles = (no_ingles/alumnos*100)
porc_repro_mat = (repro_mat/alumnos*100)

print("Nota menor en programación:", menor_prog)
print("Porcentaje alumnos sin inglés:", round(porc_no_ingles,2))
print("Número que aprobaron todas:", aprob_todas)
print("Promedio general programación:", promedio_prog)
print("Porcentaje que reprobaron matemática:", round(porc_repro_mat,2))
