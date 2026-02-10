monto = float(input("Ingrese el monto total de la compra: "))

if monto > 500000:
    inversion = monto * 0.55
    prestamo = monto * 0.30
    credito = monto - inversion - prestamo
else:
    inversion = monto * 0.70
    prestamo = 0
    credito = monto * 0.30

interes = credito * 0.20

print("Inversión de la empresa:", inversion)
print("Cantidad a crédito:", credito)
print("Intereses a pagar:", interes)

if prestamo > 0:
    print("Cantidad prestada al banco:", prestamo)
