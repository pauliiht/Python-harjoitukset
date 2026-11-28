# Sanakirjassa tieto tallennetaan avain-arvo-pareina (esim henkilön tiedot)

henkilo = {
    "nimi" : "Maija",
    "ika" : 46,
    "kaupunki" : "Espoo"
}

print(henkilo["nimi"])

henkilo["ika"] = 47

print(henkilo["ika"])

henkilo["ammatti"] = "opiskelija"

print(henkilo)
