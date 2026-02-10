temp = float(input("Ingrese la temperatura en Fahrenheit: "))

if temp > 85:
    deporte = "Natación"
elif temp > 70:
    deporte = "Tenis"
elif temp > 32:
    deporte = "Golf"
elif temp > 10:
    deporte = "Esquí"
else:
    deporte = "Marcha"

print("El deporte recomendado es:", deporte)
