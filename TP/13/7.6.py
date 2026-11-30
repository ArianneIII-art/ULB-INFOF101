def puissance(x: float, n: int) -> float:
    if n == 0:
        return 1
    elif n > 0:
        return puissance(x, n-1) * x

