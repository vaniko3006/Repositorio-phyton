# 78. Ventas por sucursal y punto de venta
num_sucursales = int(input("Número de sucursales: "))

for s in range(num_sucursales):
    cod_s = input(f"\nCódigo sucursal {s+1}: ")
    venta_esperada = float(input("Monto de venta esperado: "))
    num_pv = int(input("Número de puntos de venta: "))

    total_sucursal = 0
    pv_mayor_comision = ""
    mayor_comision = 0

    for pv in range(num_pv):
        cod_pv = input(f"Código punto de venta {pv+1}: ")
        monto_venta = float(input("Monto venta: "))
        comision = monto_venta * 0.1
        total_sucursal += monto_venta
        if comision > mayor_comision:
            mayor_comision = comision
            pv_mayor_comision = cod_pv

        print(f"Punto de venta {cod_pv}, venta neta: {monto_venta}, comisión: {comision}")

    porcentaje = total_sucursal / venta_esperada * 100
    print(f"Sucursal {cod_s}, total vendido: {total_sucursal}, % venta alcanzada: {porcentaje:.2f}%, PV con mayor comisión: {pv_mayor_comision}")
