# 80. OCEI
num_personas = int(input("Número de personas: "))
for i in range(num_personas):
    codigo_muni = input("Código municipio: ")
    edad = int(input("Edad: "))
    nivel = input("Nivel educación (N/B/S/P): ").upper()
    situacion = input("Situación (D/E): ").upper()

    if edad > 25 and nivel == "N" and situacion == "D":
        print(f"Municipio {codigo_muni} tiene persona desempleada sin educación mayor de 25 años")
