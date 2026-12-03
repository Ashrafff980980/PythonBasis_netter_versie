class klant:
    def __init__(self,klant_id,naam,telefoonnummer):
        self.klant_id = klant_id
        self.naam = naam
        self.telefoonnummer = telefoonnummer
    def __str__(self):
     return f"{self.klant_id} | {self.naam} | {self.telefoonnummer}"