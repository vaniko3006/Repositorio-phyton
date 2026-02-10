# Calcular la calificación final de computación

p1 = float(input("Ingrese la nota parcial 1: "))
p2 = float(input("Ingrese la nota parcial 2: "))
p3 = float(input("Ingrese la nota parcial 3: "))

examen_final = float(input("Ingrese la nota del examen final: "))
trabajo_final = float(input("Ingrese la nota del trabajo final: "))

promedio_parciales = (p1 + p2 + p3) / 3

nota_final = (promedio_parciales * 0.55) + (examen_final * 0.30) + (trabajo_final * 0.15)

print("La calificación final es:", nota_final)