# 60. Cálculo de intereses y descuentos

from datetime import datetime

# Cantidad de facturas a procesar
n = int(input("Número de facturas a procesar: "))

for i in range(n):
    print(f"\nFactura {i+1}:")
    num_fac = input("Número de factura: ")
    nom_cli = input("Nombre del cliente: ")
    mon_fac = float(input("Monto de la factura: "))
    fec_com = input("Fecha de compra (AAAA-MM-DD): ")
    fec_pag = input("Fecha de pago (AAAA-MM-DD): ")

    # Convertir a fecha
    fecha_compra = datetime.strptime(fec_com, "%Y-%m-%d")
    fecha_pago = datetime.strptime(fec_pag, "%Y-%m-%d")

    # Calcular días de diferencia
    dias = (fecha_pago - fecha_compra).days

    interes = 0
    descuento = 0

    if dias >= 60:
        interes = mon_fac * 0.08
    elif 31 <= dias <= 59:
        interes = mon_fac * 0.06
    elif dias <= 15:
        descuento = mon_fac * 0.02

    monto_total = mon_fac + interes - descuento

    print(f"Factura: {num_fac}")
    print(f"Cliente: {nom_cli}")
    print(f"Monto original: {mon_fac}")
    print(f"Interés por mora: {interes}")
    print(f"Descuento por pronto pago: {descuento}")
    print(f"Monto a pagar: {monto_total}")
