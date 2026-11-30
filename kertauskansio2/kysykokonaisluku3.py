# kuten edellinen mutta kysy käyttäjältä kolmenkokonaislukua
# Tarkista if ehdolla onko luku parillinen vai pariton
# Tulosta tulos käyttäjälle

laskuri = 1

while laskuri <= 5:
    luku = int(input("Anna kokonaisluku: "))
    if luku % 2 == 0:
        print(luku, "on parillinen")
    else:
        print(luku, "on pariton")
    laskuri = laskuri + 1