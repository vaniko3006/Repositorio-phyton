# 51. Sucesión
a = 6
d = 5
suma = 0

for i in range(1, 13):
    termino = a + (i-1)*d
    suma += termino
    if i == 12:
        a12 = termino

print("Término 12:", a12)  # 61
print("Suma de los 12 primeros:", suma)  # 402
