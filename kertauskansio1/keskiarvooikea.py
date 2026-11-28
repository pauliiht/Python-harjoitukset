# Tässä oikra (oma antoi oikean tuloksen mutta for jäi käyttämättä)

arvosanat = [3, 4, 5, 2, 4]
summa = 0

for arvosana in arvosanat:
    summa = summa + arvosana
    
keskiarvo = summa /len(arvosanat)

print(summa)
print(keskiarvo)