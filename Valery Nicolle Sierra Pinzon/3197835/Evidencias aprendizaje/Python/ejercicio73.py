# 73. Banco – deudas
num_clientes = int(input("Número de clientes: "))

for c in range(num_clientes):
    print(f"\nCliente {c+1}")
    cod_cliente = input("Código cliente: ")
    nombre = input("Nombre: ")
    direccion = input("Dirección: ")
    cod_estado = input("Código estado: ")
    cod_agencia = input("Código agencia: ")
    
    num_pagares = int(input("Número de pagarés del cliente: "))
    total_cliente = 0
    
    for p in range(num_pagares):
        num_pag = input("Número pagaré: ")
        fecha = input("Fecha vencimiento: ")
        monto = float(input("Monto pagaré: "))
        total_cliente += monto
        print(f"Pagaré {num_pag}: {fecha}, monto: {monto}")
    
    print(f"Total pendiente cliente: {total_cliente}, pagarés: {num_pagares}")
