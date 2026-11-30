# Kirjoita ohjelma joka laskee tuotteen myynnistä saatavan voiton.
# Luo funktio laske_voitto, joka saa parametreinään kustannus, myyntihinta ja myyty määrä
# Funktio laskee kokonaisvoiton ja palauttaa sen pääohjelmalle

def laske_voitto(kustannus, myyntihinta, maara):
    lv = (myyntihinta - kustannus) * maara
    return lv

kustannus = float(input("Anna tuotteen valmistuskustannus (€): "))
myyntihinta = float(input("Anna tuotteen myyntihinta (€): "))
maara = int(input("Kuinka monta tuotetta myytiin? "))

tulos = laske_voitto(kustannus, myyntihinta, maara)

print(f"Kokonaisvoitto: {tulos:.2f} €")

if tulos < 0:
    print("Tuotanto on tappiollista!")
else:
    print("Tuotanto on kannattavaa!")


