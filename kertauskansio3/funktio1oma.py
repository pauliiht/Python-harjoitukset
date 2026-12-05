# Kirjoita funktio nimeltä laske_ika joka:
# Saa parametrinä syntymävuoden
# Laskee iän vähentmällä syntymävuoden luvusta 2026
# Palauttaa lasketun iän return komennolla
# hei miehän sain tämän tehtyä!!
# MUISTIIN: TUO li - OLIS VOINUT KÄYTTÄÄ TOSSA JO ika

def laske_ika(syntymavuosi):
    li = 2026 - syntymavuosi
    return li

syntymavuosi = 1980
ika = laske_ika(syntymavuosi)

print(ika)


