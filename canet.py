etudiants = {}

while True:

    print("=====menu====")
    print("1-ajouter un etudiant")
    print("2-ajouter une note")
    print("3-afficher la moyenne")
    print("4-Quitter")

    option = input("entrez votre choix :").lower()

    if option == "1":
        nom = input("ajouter un nom: ").lower()
        if nom in etudiants:
            print("le nom existe déjà")
        else:
            etudiants[nom] = []
            print("nom ajouter avec succès: ")

    elif option == "2":
        print("ajouter une note")
        nom = input("entrez le nom de l'étudiant :").lower()
        if nom not in etudiants:
            print("l'etudiant introuvables ")
        else:
            
          try:
            note = float(input("donnez votre note :"))
            if 0 <= note <= 20:
                etudiants[nom].append(note)
                print("note est ajoutée avec succès")
            else:
                print("la note doit etre entre 0 et 20")
          except ValueError:
                print("veuillez entrez un nombre")
    elif option == "3":
        meilleur_nom=""
        meilleure_moyenne =-1
        
        for nom, note in etudiants.items():
            if len(note) == 0:
                print(nom, "aucune note ")
            else:
                moyenne = sum(note) / len(note)
                print("la moyenne de", nom, "est", round(moyenne, 2))
                if moyenne> meilleure_moyenne:
                    meilleure_moyenne=moyenne
                    meilleur_nom=nom
        if meilleur_nom!="":   
         print("le meilleur nom est",meilleur_nom,"avec une meilleur moyenne",meilleure_moyenne)
         print(meilleur_nom)
        else:
            print("aucun l'etudiant n'a note")
                
    elif option == "4":
        print("quitter")
        break
    else:
        print("choix invalide")

    print(etudiants)
