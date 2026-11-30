# Funktiot: kirjoita ohjelma, joka laskee tuotteen valmistuksen kokonaiskustannukset
# luo funktio laske_kustannus joka saa parametreinä valmistuskustannuksen kappaleen ja määrän mukaan
# funktio laskee kokonaiskustannuksen ja palauttaa sen return toiminnolla
# miten tää nyt ei onnistunut vaikka viimeks tuli ihan suoraan???????

def laske_kustannus(kustannus, maara):
    lk = kustannus * maara
    return lk

kustannus = float(input("Anna tuotteen valmistuskustannus (€): "))
maara = int(input("Kuinka monta tuotetta valmistetaan? "))

tulos = laske_kustannus(kustannus, maara)

print(f"Valmistuksen kokonaiskustannus on: {tulos:.2f} €")

