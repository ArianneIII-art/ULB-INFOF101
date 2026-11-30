def afficher_matrice(m: list[list]):
    for i in m:
        if len(i) != m[0]:
            raise ValueError("prbl de taile")

    for i in m:
        for j in i:
            print(i, end="")
        print()
