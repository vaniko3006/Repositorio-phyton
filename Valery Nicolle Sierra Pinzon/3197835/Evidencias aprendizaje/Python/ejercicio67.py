# 67. Deuda con pagos crecientes
deuda = 12775
pago = 100
incremento = 125
pendiente = deuda
num_pagos = 0

print("Pago\tMonto\tPendiente")
while pendiente > 0:
    num_pagos += 1
    if pago > pendiente:
        pago = pendiente
    pendiente -= pago
    print(f"{num_pagos}\t{pago}\t{pendiente}")
    pago += incremento

print("Número de pagos:", num_pagos)
print("Monto último pago:", pago - incremento)
