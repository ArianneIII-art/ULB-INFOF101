classe Fraction:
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

    def egale(self, autre: Fraction)-> bool
        return self.numerateur/self.denominateur == fraction.numerateur/fraction.denominateur
