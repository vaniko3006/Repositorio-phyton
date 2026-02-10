auto_incremento = float(input("Ingrese el incremento del automóvil: "))
terreno_incremento = float(input("Ingrese el incremento del terreno: "))

if auto_incremento > (terreno_incremento / 2):
    print("Debe comprar el automóvil.")
else:
    print("No debe comprar el automóvil.")
