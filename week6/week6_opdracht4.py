class Persoon:
    def __init__(self,naam,leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd


    def begroet (self):
        print(f"hoi,ik ben {self.naam} en ik ben {self.leeftijd}jaar oud")

persoon1=Persoon("Ashraf1",17)
persoon2=Persoon("Ashraf2",18)
persoon3=Persoon("Ashraf3",19)
persoon1.begroet()
persoon2.begroet()
persoon3.begroet()