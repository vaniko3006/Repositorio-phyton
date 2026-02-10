# 81. Ventas por estado y ciudad
num_ciudades = int(input("Número de ciudades: "))

for i in range(num_ciudades):
    cod_ciudad = input("Código ciudad: ")
    nombre = input("Nombre ciudad: ")
    unidades_vendidas = int(input("Total unidades vendidas: "))
    monto_total = float(input("Monto total vendido: "))
    comision_tienda = monto_total * 0.10
    comision_calle = monto_total * 0.15
    cod_canal_mayor = input("Código canal mayor venta: ")
    cod_vendedor_menor = input("Código vendedor menor unidades: ")

    print(f"\nCiudad {cod_ciudad} - {nombre}")
    print(f"Unidades vendidas: {unidades_vendidas}, Monto bruto: {monto_total}")
    print(f"Comisión tienda: {comision_tienda}, Comisión calle: {comision_calle}")
    print(f"Canal con mayor venta: {cod_canal_mayor}, Vendedor menor unidades: {cod_vendedor_menor}")
