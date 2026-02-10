# 49. Resultados de prueba
contA = contB = contC = contD = contE = contF = contG = contH = 0

for i in range(100):
    
    p1 = int(input("Pregunta 1 (0/1): "))
    p2 = int(input("Pregunta 2 (0/1): "))
    p3 = int(input("Pregunta 3 (0/1): "))

    if p1 == 1 and p2 == 1 and p3 == 1:
        contA += 1
    if p1 == 1 and p2 == 1 and p3 == 0:
        contB += 1
    if p1 == 1 and p2 == 0 and p3 == 1:
        contC += 1
    if p1 == 0 and p2 == 1 and p3 == 1:
        contD += 1
    if p1 == 1:
        contE += 1
    if p2 == 1:
        contF += 1
    if p3 == 1:
        contG += 1
    if p1 == 0 and p2 == 0 and p3 == 0:
        contH += 1

print("Tres correctas:", contA)
print("Primera y segunda:", contB)
print("Primera y tercera:", contC)
print("Segunda y tercera:", contD)
print("Primera al menos:", contE)
print("Segunda al menos:", contF)
print("Tercera al menos:", contG)
print("Ninguna correcta:", contH)
