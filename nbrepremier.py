def est_premier(n):
    if n<2:
        return False
    for x in range(2,n):
        print("tes avec x=",x,"rest =",n% x)
        if n % x==0:
        
         
            return False
    return True
            
valeur1= est_premier(6)
valeur2= est_premier(11)
valeur3 = est_premier(17)
print(valeur1)
print(valeur2)
print(valeur3)