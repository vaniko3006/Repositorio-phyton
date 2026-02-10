# Convertir metros a pies y pulgadas

metros = float(input("Ingrese la cantidad en metros: "))

pulgadas = metros * 39.27
pies = pulgadas // 12
pulgadas_restantes = pulgadas % 12

print("Pies:", pies)
print("Pulgadas:", pulgadas_restantes)
