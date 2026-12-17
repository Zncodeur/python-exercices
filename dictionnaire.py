etudiant = {
    "etudiant1": {"nom": "donald", "age": 26, "note": [16, 17, 19]},
    "etudiant2": {"nom": "sophistiqué", "age": 60, "note": [16, 7, 19]},
    "etudiant3": {"nom": "sédatifs", "age": 90, "note": [11, 13, 19]},
}
for cle, info in etudiant.items():
    moyenne = sum(info["note"]) / len(info["note"])

    print("la moyenne de l'etudiant", info["nom"], "est:", moyenne)
def calculer_moyenne():
    if moyenne>=10:
        return moyenne
statut= calculer_moyenne()
print(statut)