#kuten koeika.py mutta vaihtoehsot lapsi alle 13v, nuori 13-17 ja aikuinen 18 tai yli



ika = int(input("Kerro ikäsi? "))

if ika < 13:
    print("Lapsi")
elif ika >= 18:
    print("Aikuinen")    
else:
    print("Nuori")
