class klant:
    def __init__(self,klant_id,naam,telefoonnummer):
        self.klant_id = klant_id
        self.naam = naam
        self.telefoonnummer = telefoonnummer

def klanten ():
    lijst = [
         klant(1,"Ashraf","0612345678"),
         klant(2,"ashraf9","0638383919"),
         klant(3,"ashraf5","0618293910"),
         klant(4,"ashraf2","0618391038"),
         klant(5,"ashraf3","0618283919"),
    ]
    return lijst

klantenlijst = klanten()



