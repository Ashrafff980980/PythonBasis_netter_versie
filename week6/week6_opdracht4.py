class Persoon:
    def __init__(self,naam,leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd

        def begroet (self):
            print(f"hoi,ik ben {self.naam} en ik ben {self.leeftijd}jaar oud")

persoon1=Persoon("Ashraf",17)
print(persoon1.naam)
Persoon.begroet()
print(persoon1.leeftijd)
persoon2=Persoon("solaiman",16)
print(persoon2.naam)
print(persoon2.leeftijd)
persoon3=Persoon("Zacky",16)
print(persoon3.naam)
print(persoon3.leeftijd)
