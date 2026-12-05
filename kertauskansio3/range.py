# Muista rangen kanssa: ei huomioi vikaa lukua koska lopettaa loopin edelliseen = 5 on jo ns. yli rangen
# Eli tää laskee yhteen luvut 1,2,3 ja 4

summa = 0

for i in range(1, 5):
    summa = summa + i
    
print(summa)