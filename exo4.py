while True:
    try:
        nombre = int(input("entrez un nombre compris entre 1 et 10: "))
        if 1 <= nombre <= 10:
            print("bravo vous avez saisir", nombre)
            break
        else:
            print(
                "option non prise en compte. le nombre doit etre compris entre 1 et 10"
            )

    except ValueError:
        print(" entrez un nombre entier")
