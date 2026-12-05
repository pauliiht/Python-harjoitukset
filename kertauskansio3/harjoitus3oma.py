# Luo tyhjä lista numerot
# Kysy käyttäjältä 3 kokonaislukua for silmukalla
# Lisää luvut listaan
# Käy listan luvut läpi for silmukalla
# Tulosta ne luvut, jotka ovat suurempia kuin 10
# Laskee ja tulostaa kaikkien lukujen summan
# JEEEEE, TÄÄ MENI OIKEIN
# EIHÄN TÄÄ VAIKEE OLE VERRATTUNA KOULUN TEHTÄVIIN, MUTTA JOS NÄÄ PERUSTEIDEN TOISTAMINEN AUTTAIS TENTISSÄ


numerot = []

for i in range(3):
    luku = int(input("Anna kokonaisluku: "))
    numerot.append(luku)

for luku in numerot:
    if luku > 10:
        print("Suurempi kuin 10:", luku)

print("Kokonaislukujen summa on:", sum(numerot))