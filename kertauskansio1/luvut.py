# Kysy käyttäjältä 5 lukua
# Tallenna luvut listaan
# Tulosta lopuksi luvut, jotka ovat suurempia kuin 10

numerot = []
laskuri = 0

while laskuri < 5:
    luku = int(input("Anna luku: "))
    numerot.append(luku)
    laskuri = laskuri + 1
    
for luku in numerot:
    if luku > 10:
        print(luku)

