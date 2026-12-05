# Luo tyhjä lista numerot
# Kysy käyttäjältä 3 kokonaislukua
# Lisää luvut listaan
# Tulostaa listan suurimman luvun
# Tulostaa listan lukujen keskiarvon






numerot = []

luku1 = int(input("Anna kokonaisluku: "))
numerot.append(luku1)

luku2 = int(input("Anna kokonaisluku: "))
numerot.append(luku2)

luku3 = int(input("Anna kokonaisluku: "))
numerot.append(luku3)

keskiarvo = sum(numerot) / len(numerot)

print(max(numerot))
print(keskiarvo)



