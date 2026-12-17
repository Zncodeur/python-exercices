liste=[12, 8, 15, 17, 9, 14]
somme=0
max=0
min=20
for x in liste:
    if x>max:
     max=x
    if x<min:
     min=x
    somme+=x
    moyenne= somme/6
print("la moyenne de la liste est:",moyenne)

print("le nombre le plus grand est:",max)
print("le nombre le plus petit est",min)