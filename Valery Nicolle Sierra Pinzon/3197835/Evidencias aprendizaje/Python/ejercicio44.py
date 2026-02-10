hipoteca = float(input("Ingrese el monto de la hipoteca: "))

if hipoteca < 1000000:
    inversion_persona = hipoteca * 0.50
    inversion_socio = hipoteca * 0.50
else:
    inversion_persona = hipoteca
    resto = hipoteca - inversion_persona
    inversion_socio = resto / 2
    inversion_persona = inversion_persona + (resto / 2)

print("Inversión de la persona:", inversion_persona)
print("Inversión del socio:", inversion_socio)
