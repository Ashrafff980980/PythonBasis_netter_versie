from week8_opdracht6_deel1 import Contact
adresblokje=[]

while True:
    keuze=input("1=toevoegen/2=bekijken/3=stoppen:").strip()
    if keuze == "1":
        naam=input("naam:")
        telefoon=input("telefoon:")
        adresblokje.append(naam)
        adresblokje.append(telefoon)
        print("opgeslagen")

    elif keuze == "2":
        if len(adresblokje)==0:
            print("Het adresboek is nog leeg.Kies eerst 1 om iemand toe te voegen.")
        for person in adresblokje:
            print(person)

    elif keuze == "3":
        print("gestopt")
        break
    else:
        print("ongelidge keuze kan alleen 1,2,3")

