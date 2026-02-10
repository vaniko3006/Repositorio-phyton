# 58. Interés diario
capital = float(input("Capital inicial: "))
tasa = float(input("Tasa de interés (ej. 0.06): "))
semanas = int(input("Duración en semanas: "))

dias = semanas * 7

for i in range(dias):
    interes = capital * tasa / 365
    capital += interes

print("Capital acumulado:", round(capital, 2))
