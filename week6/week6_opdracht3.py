class Persoon:
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd

    def begroet (self):
        print(f"hoi,ik ben {self.naam}en ik ben {self.leeftijd}jaar oud")

persoon=Persoon("ashraf",17)
persoon.begroet()