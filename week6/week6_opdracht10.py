class Klant:
    def __init__(self,klant_id, name,telefoonnummer):
        self.name = name
        self.telefoonnummer = telefoonnummer


    def __str__(self):
         return f"{self.name} | {self.telefoonnummer} | {self.klant_id}"

    def controleerdt_telefoonummer(self):
         if len(self.telefoonnummer) !=10:
             print(f"waarschuwing:Telefoonnummer van {self.name} heeft geen 10 cijfers")

klant1 = Klant(1, "Ashraf1", "06313453")
klant2 = Klant(2, "Ashraf2", "0623421359")
klant1.controleerdt_telefoonummer()
klant2.controleerdt_telefoonummer()