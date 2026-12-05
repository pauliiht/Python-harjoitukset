# Tässä vaihtoehtoinen tekotapa tuohon omaan versioon.
# Omakin oli ihan oikein, mutta pitäisi oppia käyttämään #tehokkaampaa" tapaa

numerot = []

for i in range(3):
    luku = int(input("Anna kokonaisluku: "))
    numerot.append(luku)
    
keskiarvo = sum(numerot) / len(numerot)

print("Suurin luku on:", max(numerot))
print("Lukujen keskiarvo on:", keskiarvo)

