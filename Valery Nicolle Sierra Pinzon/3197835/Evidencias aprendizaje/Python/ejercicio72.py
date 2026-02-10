# 72. Fuerza de atracción satélites
G = 6.67259e-11
M = 5.97e24  # Masa Tierra
num_sat = int(input("Número de satélites: "))

f_max = f_min = f_total = 0
masa_max = masa_total = 0
altura_min = altura_max = 0

for i in range(num_sat):
    print(f"\nSatélite {i+1}")
    masa = float(input("Masa satélite (kg): "))
    altura = float(input("Altura (m): "))

    fuerza = G * masa * M / altura**2
    f_total += fuerza
    masa_total += masa

    if i == 0 or fuerza > f_max:
        f_max = fuerza
    if i == 0 or fuerza < f_min:
        f_min = fuerza
    if i == 0 or masa > masa_max:
        masa_max = masa
    if i == 0 or altura > altura_max:
        altura_max = altura
    if i == 0 or altura < altura_min:
        altura_min = altura

print("\nResultados 72:")
print("Mayor fuerza:", f_max)
print("Menor fuerza:", f_min)
print("Fuerza promedio:", f_total/num_sat)
print("Mayor masa:", masa_max)
print("Masa promedio:", masa_total/num_sat)
print("Altura mínima:", altura_min)
print("Altura máxima:", altura_max)
