# Kirjoita ohjelma joka:
# Kysyy käyttäjältä viisi lukua
# Tallentaa luvut listaan
# Tulostaa lopuksi lukujen summan

numerot = []
summa = 0

for i in range(5):
    luku = int(input("Anna luku: "))
    numerot.append(luku)
    
for luku in numerot:
    summa = summa + luku

print("Lukujen summa on", summa)



