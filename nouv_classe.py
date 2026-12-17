class livre:
    def __init__(self,titre,auteur):
        self.titre= titre
        self.auteur=auteur
        self.pages_lues=0
    def lire(self,nombre):
        self.pages_lues=self.pages_lues+nombre
  

power= livre("exellent choix","donald")
power.lire(30)
oyono= livre("le prix a payer","kortex")
oyono.lire(8)
print(power.titre,power.auteur,power.pages_lues)
print(oyono.titre,oyono.auteur,oyono.pages_lues)