def pgcd(x: int, y: int) -> int:
    if y == 0:
        return x
    else:
        return pgcd(y, x % y)
