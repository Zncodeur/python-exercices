def compter_voyelles(texte):
    voyelles = ["a", "e", "i", "o", "u"]
    compteur = 0
    for lettre in texte.lower():
        if lettre in voyelles:
            compteur+=1
    return compteur

print(compter_voyelles("bonjour"))    # 3
print(compter_voyelles("Python"))     # 1
print(compter_voyelles("rythme"))     # 1