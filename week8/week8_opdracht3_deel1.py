class Klant:
    def __init__(self, klant_id, name, telefoonnummer):
        self.klant_id = klant_id
        self.name = name
        self.telefoonnummer = telefoonnummer

    def __str__(self):
        return f"{self.klant_id} | {self.name} | {self.telefoonnummer}"