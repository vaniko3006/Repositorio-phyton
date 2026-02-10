# Escriba un algoritmo para producir una tabla de conversión de temperatura para convertir valores
# en grados Fahrenheit a su equivalente en grados Celsius, grados Kelvin y grados Rankine.

# 48. Tabla de conversión de temperaturas
print("Fahrenheit  Celsius  Kelvin  Rankine")

# Primer rango: 28 a 54 paso 1
for F in range(28, 55, 1):
    C = 5*(F-32)/9
    R = F + 459.67
    K = C + 273.15
    print(f"{F:10}  {C:7.2f}  {K:6.2f}  {R:7.2f}")

# Segundo rango: 450 a 950 paso 50
for F in range(450, 951, 50):
    C = 5*(F-32)/9
    R = F + 459.67
    K = C + 273.15
    print(f"{F:10}  {C:7.2f}  {K:6.2f}  {R:7.2f}")

# Tercer rango: -50 a 250 paso 10
for F in range(-50, 251, 10):
    C = 5*(F-32)/9
    R = F + 459.67
    K = C + 273.15
    print(f"{F:10}  {C:7.2f}  {K:6.2f}  {R:7.2f}")
