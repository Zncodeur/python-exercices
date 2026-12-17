class Etudiant:
    def __init__(self, nom):
        self.nom = nom
        self.notes = []

    def ajouter_note(self, note):
        self.notes.append(note)

    def moyenne(self):
        if len(self.notes) == 0:
            return None
        return sum(self.notes) / len(self.notes)


papa = Etudiant("papa")
maman = Etudiant("maman")
frère = Etudiant("frère")

maman.ajouter_note(13)
maman.ajouter_note(11)
maman.ajouter_note(14)

papa.ajouter_note(16)
papa.ajouter_note(15)
papa.ajouter_note(17)

liste = [papa, maman, frère]
meilleur_nom = ""
meilleur_moy = -1
for x in liste:
    moy = x.moyenne()
    if moy is None:
        print(x.nom, "pas de note")
    else:
        print(x.nom, ":", round(moy,2))
        if moy > meilleur_moy:
         meilleur_moy = moy
         meilleur_nom = x.nom
print("meilleur nom: ", meilleur_nom)
print("meilleur moyenne: ", round(meilleur_moy,2))
