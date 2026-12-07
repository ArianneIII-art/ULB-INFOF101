class Monome:
    def __init(self, coef: float, degre: int):
        if degre < 0:
            raise ValueError("deg need to be a positive or null")

        self.coef = coef
        self.degre = degre
    
    def  __add__(self, other):
        if self.degre != other.degre:
            raise ValueError("deg pas les meme")
        
        return Monome(self.coef + other.coef, self.degre)

    def __sub__(self, other):
        if self.degre != other.degre:
            raise ValueError("deg pas les meme")
        
        return Monome(self.coef - other.coef, self.degre)
    
    def __neg__(self):
        return Monome(-self.coef, self.degre)

    def __mul__(self, other):
        if isinstance(other, Monome):
            return Monome(other.coef * self.coef, other.degre * self.degre)
        elif isinstance(other, int, float):
            return Monome(self.coef*other, self.degre)

    def afficher(self, end="\n"):
        to_print = ""

        if coef == 1 and degre == 0:
            to_print = "1"

        elif coef == 1:
            to_print = f"x^{self.degre}"

        elif coef == -1:
            to_print = f"-x^{self.degre}"

        elif degre == 0:
            to_print = f"{self.coef}"

        else:
            to_print = f"{self.coef}x^{self.degre}"

        print(to_print, end=end)

    def evaluer(self, x: float)-> float:
        return self.coef * (x ** self.degre)

    def deriver(self) -> Monome:
        return Monome(self.coef*self.degre, self.degre-1)
