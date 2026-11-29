
numerot = []
summa = 0

for i in range(5):
    luku = int(input("Anna luku: "))
    numerot.append(luku)

for luku in numerot:
    summa = summa + luku
    keskiarvo = summa / len(numerot)
    
print(summa)
print(keskiarvo)

