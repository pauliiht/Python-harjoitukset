## Funktio jossa return-komento palauttaa tuloksen ohjelmiston käyttöön

def laske_summa(luku1, luku2):
    summa = luku1 + luku2
    return summa
    
tulos = laske_summa(10,5)

print(tulos)

## Muuten "sama" mutta tulos ei palaa ohjelmiston käyttöön (ei return-komentoa)

def laske_summa(luku1, luku2):
    summa = luku1 + luku2
    print(summa)
    
laske_summa(10,5)
