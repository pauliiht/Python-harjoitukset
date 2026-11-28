# Kysy käyttäjältä ikä
# Tallenna ikä muuttujaan
# Tarkista ikä if-rakenteella
# Jos ikä on vähintään 18, tulosta Olet täysi-ikäinen
# Muussa tapauksessa tulostaa Olet alaikäinen

def aikuinen(ika):
    ika = int(input("Kerro ikäsi: "))  
    return(ika)

ika = int(input("Kerro ikäsi: ")) 

if ika >= 18:
    print("Olet täysi-ikäinen")
else:
    print("Olet alaikäinen")
     
 
 