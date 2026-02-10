# Calcular el total de dinero según billetes

n1 = int(input("Billetes de 50000: "))
n2 = int(input("Billetes de 20000: "))
n3 = int(input("Billetes de 10000: "))
n4 = int(input("Billetes de 5000: "))
n5 = int(input("Billetes de 2000: "))
n6 = int(input("Billetes de 1000: "))
n7 = int(input("Billetes de 500: "))
n8 = int(input("Billetes de 100: "))

total = (n1*50000 + n2*20000 + n3*10000 + n4*5000 +
         n5*2000 + n6*1000 + n7*500 + n8*100)

print("Total de dinero en el banco:", total)
