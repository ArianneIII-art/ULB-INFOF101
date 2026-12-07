class Fraction:
    def __init__(self, numerateur: int, denominateur: int):
        if denominateur == 0:
            raise ValueError()

        self.numerateur = numerateur
        self.denominateur = denominateur

    def afficher(self):
        print(f"{self.numerateur}/{self.denominateur}")

    def additionner(self, fraction: Fraction)-> Fraction:
        return Fraction(self.numerateur*fraction.denominateur + fraction.numerateur*self.denominateur, self.numerateur*self.denominateur)

    def soustraire(self, fraction: Fraction) -> Fraction:
        return Fraction(self.numerateur*fraction.denominateur - fraction.numerateur*self.denominateur, fraction.denominateur*self.denominateur)

    def multiplier(self, fraction: Fraction) -> Fraction:
        return Fraction(self.numerateur*fraction.numerateur, self.denominateur*fraction.denominateur)

    def diviser(self, fraction: Fraction) -> Fraction:
        return Fraction(self.numerateur*fraction.denominateur, self.denominateur*fraction.numerateur)

    def inverse(self) -> Fraction:
        return Fraction(self.denominateur, self.numerateur)

    def oppose(self) -> Fraction:
        return Fraction(-self.denominateur, self.numerateur)

    def egale(self, autre: Fraction)-> bool:
        return self.numerateur/self.denominateur == fraction.numerateur/fraction.denominateur

    def __str__(self):
        return f"{self.numerateur}/{self.denominateur}"

    def __eq__(self, other):
        self.egale(other)

    def __add__(self,other):
        return self.additionner(other)

    def __sub__(self,other):
        return self.soustraire(other)

    def __mul__(self,other):
        return self.multiplier(other)

    def __truediv__(self,other):
        return self.diviser(other)
    
    def __neg__(self):
        return self.oppose()
    
    def __lt__(self, other):
        if isinstance(other, float, int):
            return self.numerateur/self.denominateur < other
        
        elif isinstance(other, Fraction):
            return self.numerateur/self.denominateur < other.numerateur/other.denominateur

        else:
            raise ValueError("pas un type supporté")