capital = float(input("Ingrese el dinero invertido: "))
interes = float(input("Ingrese los intereses generados: "))

if interes > 7000:
    total = capital + interes
    print("Se reinvierte el interés.")
    print("Dinero final en la cuenta:", total)
else:
    print("No se reinvierte el interés.")
    print("Dinero final en la cuenta:", capital)
