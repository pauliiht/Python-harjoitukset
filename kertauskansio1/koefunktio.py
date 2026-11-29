# Kirjoita funktio laske_ika, joka:
# Laskee iän vähentämällä syntymävuoden luvusta 2026
# Palauttaa lasketun iän return toiminnolla
# Kutsu funktiota syntymävuodella 2020 ja tulosta tulos

def laske_ika(syntymavuosi):
    ika = 2026 - syntymavuosi
    return ika

syntymavuosi = 2000

tulos = laske_ika(2000)
print(tulos)

# Miten saakeli tää on niiiiiiin vaikeeta!
# Jos on funktio, niin pääohjelmassa sitä pitää kutsua jos sitä on tarkoitus käyttää laske_ika
 