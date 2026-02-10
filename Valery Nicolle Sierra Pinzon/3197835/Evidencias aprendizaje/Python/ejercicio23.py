M = float(input("Ingrese los kilogramos de harina (M): "))
N = float(input("Ingrese los litros de aceite (N): "))
B1 = float(input("Ingrese el precio del bulto de harina (B1): "))
B2 = float(input("Ingrese el precio de la caja de aceite (B2): "))
B3 = float(input("Ingrese el precio por kg de harina suelta (B3): "))
B4 = float(input("Ingrese el precio por litro de aceite suelto (B4): "))

bultos_harina = M // 24
sobrante_harina = M % 24

cajas_aceite = N // 15
sobrante_aceite = N % 15

ingreso_harina = (bultos_harina * B1) + (sobrante_harina * B3)
ingreso_aceite = (cajas_aceite * B2) + (sobrante_aceite * B4)

ingreso_total = ingreso_harina + ingreso_aceite

print("El ingreso total es:", ingreso_total)

# M = 452
# N = 197
# B1 = 132
# B2 = 180
# B3 = 7.50
# B4 = 14.50
# Resultado → 4895
