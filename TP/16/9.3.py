def trace(matrice: list[list]):
    try:
        dimension = len(matrice)
        for i in matrice:
            if len(i) != dimension:
                return None
        res = 0
        for i in range(dimension):
            res += matrice[i][i]
        return res
    except:
        return None