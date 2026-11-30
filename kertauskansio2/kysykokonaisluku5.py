# otetaan vielä kerran kun tuntuu olevan tämä niin taas vaikee.

laskuri = 1

while laskuri <= 5:
    luku = int(input("Anna kokonaisluku: "))
    if luku % 2 == 0:
        print("Luku on parillinen")
    else:
        print("Luku on pariton")
    laskuri = laskuri + 1