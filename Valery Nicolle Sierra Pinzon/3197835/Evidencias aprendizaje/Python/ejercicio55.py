# 55. Sumatoria ∑((k^2+1)/k) ≤ 1000
suma = 0
k = 1

while True:
    termino = (k**2 + 1)/k
    if suma + termino > 1000:
        break
    suma += termino
    k += 1

print("Número de términos necesarios:", k-1)
print("Suma aproximada:", suma)
