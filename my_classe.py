class etudiant:
    def __init__(self,nom):
        self.nom = nom
        self.notes= []
        # self.age= age
    def ajouter_note(self,note):
        self.notes.append(note)
    def les_ages(self,age):
        self.age=age
        
        
zene= etudiant("donald")
zene.ajouter_note(19)
zene.les_ages(26)
print("nom :",zene.nom,";notes :",zene.notes,";age:",zene.age)
