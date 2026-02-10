km = float(input("Ingrese los kilómetros recorridos: "))

if km <= 300:
    pago = 5000
elif km <= 1000:
    pago = 5000 + (km - 300) * 200
else:
    pago = 5000 + (700 * 200) + (km - 1000) * 150

print("Total a pagar:", pago)
