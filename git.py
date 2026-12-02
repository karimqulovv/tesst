print("Salom, github")

class Kitob:
    def __init__(self, nom, narx):
        self.nom = nom
        self.narx = narx
        
        
    def chegirma(self, foiz):
        return self.narx * (100 - foiz) / 100
    
    def chop_et(self):
        print(self.nom, "-", self.narx, "so'm")
        
k = Kitob("O'tgan kunlar", 45000)
k.chop_et()
print(k.chegirma(10))        