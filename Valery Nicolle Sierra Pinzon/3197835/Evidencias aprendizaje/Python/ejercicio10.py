# Conversión de monedas

chelines = float(input("Ingrese cantidad en chelines austriacos: "))
pesetas_chelines = chelines * 956.871 / 100
print("Equivalente en pesetas:", pesetas_chelines)

dracmas = float(input("Ingrese cantidad en dracmas griegos: "))
pesetas_dracmas = dracmas * 88.607 / 100
francos = pesetas_dracmas / 20.110
print("Equivalente en francos franceses:", francos)

pesetas = float(input("Ingrese cantidad en pesetas: "))
dolares = pesetas / 122.499
liras = pesetas / 9.289 * 100

print("Equivalente en dólares:", dolares)
print("Equivalente en liras italianas:", liras)
