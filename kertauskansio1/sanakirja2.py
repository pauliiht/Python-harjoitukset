henkilo = {
    "nimi" : "Pauliina",
    "ika" : 46,
    "ammatti" : "projektipaallikko"
}

#tulostaa kaikki henkilön tiedot:
print(henkilo)

# lisää henkilölle kaupungin:
henkilo["kaupunki"] = "Espoo"

#muuttaa iän 46 -> 38:
henkilo["ika"] = 38

#poistaa ammatin:
del(henkilo["ammatti"])

henkilo["ammatti"] = "Puuseppa"

#tulostaa pelkän iän:
print(henkilo["ika"])

# tulostaa pelkän nimen:
print(henkilo["nimi"])

#tulostaa tiedot joita jäljellä:
print(henkilo)
