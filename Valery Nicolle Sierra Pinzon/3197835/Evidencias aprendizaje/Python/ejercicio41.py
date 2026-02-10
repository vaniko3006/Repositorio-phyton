hectareas = float(input("Ingrese el tamaño del bosque en hectáreas: "))

metros = hectareas * 10000

if metros > 1000000:
    pino = metros * 0.70
    oyamel = metros * 0.20
    cedro = metros * 0.10
else:
    pino = metros * 0.50
    oyamel = metros * 0.30
    cedro = metros * 0.20

num_pinos = (pino / 10) * 8
num_oyameles = (oyamel / 15) * 15
num_cedros = (cedro / 18) * 10

print("Pinos a sembrar:", num_pinos)
print("Oyameles a sembrar:", num_oyameles)
print("Cedros a sembrar:", num_cedros)
