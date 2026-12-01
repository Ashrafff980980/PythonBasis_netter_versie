class klant:
    def __init__(self,klant_id,naam,telefoonnummer):
        self.klant_id = klant_id
        self.naam = naam
        self.telefoonnummer = telefoonnummer
    def __str__(self):
     return f"{self.klant_id} | {self.naam} | {self.telefoonnummer}"
def creer_klanten ():
    klanten = [
         klant(1,"Ashraf1","0612345678"),
         klant(2,"ashraf2","0638383919"),
         klant(3,"ashraf3","0618293910"),
         klant(4,"ashraf4","0618391038"),
         klant(5,"ashraf5","0618283919"),
    ]
    return klanten
klanten_lijst = creer_klanten()

for klanten in klanten_lijst:
    print(klanten)
