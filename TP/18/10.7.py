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

class Polynome:
    def __init__(self, *monomes: Monome):
        if len(monomes) < 1:
            raise ValueError("Polynome vide")
        
        max_deg = 0
        for i in monomes:
            max_deg = max_deg if i.degre < max_deg else i.degre

        self.monomes: list[Monome] = [0 for i in range(max_deg)]

        for i in monomes:
            if self.monomes[i.degre] != 0:
                raise ValueError("multiple monome of the same degree")
            
            self.monomes[i.degre] = i
    
    def __len__(self):
        return len(self.monomes)

    @property
    def degree(self):
        return len(self)
    
    def __call__(self, x):
        return sum([i.evaluer(x) for i in self.monomes])
    
    def __str__(self):
        return " + ".join([i.afficher(end="") for i in self.monomes])
    
    def  __add__(self, other: Polynome):
        if isinstance(other, Polynome):
            ret = Polynome()
            for i in self.monomes:
                ret.monomes[i.degre] = self.monomes[i.degre] + i
            for i in other.monomes:
                ret.monomes[i.degre] = i if self.monomes[i.degre] == 0 else self.monomes[i.degre] + i

        raise ValueError("utilise le bon type du con")
    
    def __sub__(self, other: Polynome):
        if not(isinstance(other, Polynome)):
            raise ValueError("utilise le bon type du con")

        ret = Polynome()
        for i in self.monomes:
            ret.monomes[i.degre] = self.monomes[i.degre] + i

        for i in other.monomes:
            ret.monomes[i.degre] = -i if self.monomes[i.degre] == 0 else self.monomes[i.degre] - i
        return ret

    def __mul__(self, other: int|float):
        if not(isinstance(other, int, float)):
            raise ValueError("du con")

        ret = Polynome()
        for i in self.monomes:
            Polynome.monomes.append(Monome(i.coef*other, i.degre))
        
        return ret