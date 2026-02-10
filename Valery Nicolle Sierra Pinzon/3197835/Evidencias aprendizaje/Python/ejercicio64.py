# 64. Serie 1 + 1/2 + 1/4 + ...
suma = 0
t = 0
valor = 1

while suma + valor <= 1.99:
    suma += valor
    t += 1
    valor /= 2

print("Número de términos necesarios:", t)
print("Valor de la suma:", suma)
