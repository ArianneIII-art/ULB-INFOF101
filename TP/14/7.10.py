def triangle_pascal(i: int, j: int) -> int:
    if i == 0:
        return 1 if j == 0 else 0
    elif i == 1:
        return 1 if j in (0,1) else 0
    else:
        return triangle_pascal(i-1, j-1) + triangle_pascal(i-1, j)
