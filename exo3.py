stock = {"riz": 10, "huile": 0, "sucre": 5, "sel": 0}
meilleur_poduit=""
quantit_eleve=-1
total= 0
for x,valeur in stock.items():
    if valeur==0:
        print(x,":rupture")
    total+=valeur
    if quantit_eleve<valeur:
        meilleur_poduit=x
        quantit_eleve=valeur
        
print("Total :", total)
print("Plus grand stock :", meilleur_poduit, "(",quantit_eleve, ")")