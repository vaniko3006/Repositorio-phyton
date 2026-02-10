# 70. Temperaturas
dias = 0
suma_max = 0
suma_min = 0
errores = 0

while True:
    max_temp = float(input("Temperatura máxima (0,0 para fin): "))
    min_temp = float(input("Temperatura mínima (0,0 para fin): "))
    if max_temp == 0 and min_temp == 0:
        break
    dias += 1
    suma_max += max_temp
    suma_min += min_temp
    if not (14 <= max_temp <= 30) or not (14 <= min_temp <= 30):
        errores += 1

print("Número de días:", dias)
print("Media máxima:", suma_max/dias if dias>0 else 0)
print("Media mínima:", suma_min/dias if dias>0 else 0)
print("Número de errores:", errores)
print("Porcentaje de errores:", (errores/dias*100) if dias>0 else 0)
