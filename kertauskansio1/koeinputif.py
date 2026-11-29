# Kirjoita ohjelma joka:
# kysyy käyttäjän iän
# muuttaa vastauksen kokonaisluvuksi
# tarkistaa onko ikä vähintään 18
# tulostaa joko täsyi-ikäinen tai alaikäinen



ika = int(input("Kerro ikäsi? "))

if ika >= 18:
    print("Täysi-ikäinen")
else:
    print("Alaikäinen")