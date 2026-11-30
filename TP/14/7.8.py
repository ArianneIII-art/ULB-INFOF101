def flatten(liste):
    res = []
    for elem in liste:
        if isinstance(elem, list):
            res += flatten(elem)
        else:
            res.append(elem)
    return res
