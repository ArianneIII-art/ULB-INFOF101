App = str
Dossier = tuple[str, list["App | Dossier"]]

def chercher(dosier, to_find):
    res = []
    if isinstance(dosier, tuple):
        res += chercher(dosier[1], to_find)
    else:
        for elem in dosier:
            if isinstance(elem, tuple):
                res += chercher(elem[1], to_find)
            elif to_find.lower() in elem.lower():
                res.append(elem)
    return res
