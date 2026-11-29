# Luo ohjelma jossa:
# on lista
# käydään lista läpi for silmukalla
# jos luku on suurempi kuin 10, tulostetaan luku
# muussa tapauksessa tulostus "pieni luku"



numerot = [4, 8, 12, 16]

for luku in numerot:
    if luku > 10:
        print(luku)
    else:
        print("Pieni luku")
    