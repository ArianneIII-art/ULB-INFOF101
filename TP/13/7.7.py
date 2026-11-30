def contient(n: int, d: int)-> bool:
    if n // 10 == 0:
        return n == d
    else:
        if n % 10 == d:
            return True
        else:
            return contient(n//10, d)

