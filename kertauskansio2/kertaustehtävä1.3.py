# Kirjoita ohjelma joka analysoi tehtaan päivittäisiä tuotantomääriä
# Ohjelmassa valmis lista jossa viiden päivän tuotanomäärät
# Luo funktio analysoi_tuotanto, joka saa parametrinään listan tuotantomääristä
# Funktio laskee for silmukan avulla kaikkien päivien tuotantomäärät yhteen ja palauttaa kokonaismäärän
# Pääohjelma kutsuu funktiota ja tulostaa tuotannon kokonaismäärän ja keskimääräisen päivätuotannon
# Nyt onnistu paljon paremmin, parit rivit joutu kysymään kaverilta ku tulosti 5 kertaa luvut (puuttu toi summa=0...)

tuotanto = [120, 150, 90, 180, 160]

def analysoi_tuotanto(tuotanto):
    summa = 0
    for luku in tuotanto:
        summa += luku
    return summa
  
print("Tuotantomäärät:", tuotanto)
    
summa = analysoi_tuotanto(tuotanto)
print("Tuotanto yhteensä:", summa, "kpl")

keskiarvo = summa / len(tuotanto)
print("Keskimääräinen päivätuotanto:", keskiarvo, "kpl")
    
suurin = max(tuotanto)
print("Suurin yksittäinen tuotanto päivää kohden on:", suurin,  "kpl")