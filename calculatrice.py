class calculatrice:
    def __init__(self,a,b):
        self.a=a
        self.b=b
        self.res=0
    def addiction(self):
        self.res = sum(self.a,self.b)
        return self.res
    

    def multiplication(self):
            return self.a*self.b
            
pr = calculatrice(4,9)
print(pr.addiction())     
