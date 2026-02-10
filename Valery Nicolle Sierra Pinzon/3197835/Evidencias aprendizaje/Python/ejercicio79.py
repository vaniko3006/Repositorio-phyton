# 79. Librería autores
num_autores = int(input("Número de autores: "))

total_libros = 0
ciencia_ficcion = 0
romance = 0
autor_mas_libros = ""
max_libros = 0

for i in range(num_autores):
    apellido = input(f"\nApellido autor {i+1}: ")
    num_libros = int(input("Número de libros: "))
    total_libros += num_libros
    if num_libros > max_libros:
        max_libros = num_libros
        autor_mas_libros = apellido

    cf = 0
    r = 0
    for l in range(num_libros):
        codigo = input(f"Código libro {l+1}: ")
        genero = input("Género: ").lower()
        paginas = int(input("Número de páginas: "))

        if genero == "ciencia ficción":
            cf += 1
        if genero == "romance":
            r += 1

    ciencia_ficcion += cf
    romance += r
    print(f"Autor {apellido}, total páginas escritas: {paginas}")

print(f"\nPorcentaje libros ciencia ficción: {ciencia_ficcion/total_libros*100:.2f}%")
print(f"Cantidad libros ciencia ficción y romance: {ciencia_ficcion + romance}")
print(f"Autor con más libros: {autor_mas_libros}, cantidad: {max_libros}")
