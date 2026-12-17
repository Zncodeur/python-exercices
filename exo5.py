class compte:
    def __init__(self, titiulaire):
        self.titiulaire = titiulaire
        self.solde = 0

    def deposer_montant(self, montant):
        self.montant = montant
        self.solde += montant
        # print("mon solde:",self.solde)

    def retirer_montant(self, retrait):
        self.retrait = retrait
        if self.solde < self.retrait:
            print("solde insuffisant votre montant est de", self.retrait)
        else:
          self.solde = self.solde-self.retrait
        #   print("vous avez retirez",self.retrait,'nouvel solde: ',self.solde)
        
        


compte1 = compte("joel")
compte1.deposer_montant(340000)
compte1.retirer_montant(200000)
print(
    "le compte de",
    compte1.titiulaire,
    "solde actuel : ",
    compte1.montant,
    "vous avez retirez: ",
    compte1.retrait,
    "il vous reste:",
    compte1.solde
    
)
