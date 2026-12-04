class Contact:
    def __init__(self, name, telefoonnummer):
        self.name = name
        self.email =telefoonnummer

    def __str__(self):
        return f"{self.name} {self.email}"

