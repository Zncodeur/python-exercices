class Etudiant:
    def __init__(self, nom):
        self.nom = nom
        self.notes =[]

    def ajouter_note(self, note):
        self.notes.append(note)

    def méthode_moyenne(self):
        if len(self.notes) == 0:
            return None
        return sum(self.notes) / len(self.notes)


zene = Etudiant("zene")
zene.ajouter_note(14)
zene.ajouter_note(18)
zene.ajouter_note(19)

enoc = Etudiant("Enoc")
enoc.ajouter_note(19)
enoc.ajouter_note(18)
enoc.ajouter_note(20)

cherif = Etudiant("cherif")

liste = [zene, enoc, cherif]

meilleur_nom = ""
meilleure_moyenne = -1

for x in liste:
    moy = x.méthode_moyenne()
    if moy is None:
        print(x.nom, "pas de note")
    else:
        print(x.nom, ":", moy)
        if moy > meilleure_moyenne:
          meilleure_moyenne = moy
          meilleur_nom = x.nom
if meilleur_nom != "":
  print("meilleur nom: ", meilleur_nom)
  print("meilleur moyenne: ", meilleure_moyenne)
