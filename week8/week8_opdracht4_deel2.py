from week8_opdracht4_deel1 import *
def creer_klanten():
    klanten = [
         klant(1,"Ashraf1","0612345678"),
         klant(2,"ashraf2","0638383919"),
         klant(3,"ashraf3","0618293910"),
         klant(4,"ashraf4","0618391038"),
         klant(5,"ashraf5","0618283919"),
    ]
    return klanten
if __name__ == "__main__":
    #deze kan je alleen doen in deze bestand en niet in andere als je gaat importeren
    klanten_lijst = creer_klanten()
for klanten in klanten_lijst:
    print(klanten)
