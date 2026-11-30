def  preparer_commande(inf,outf):
    res = dict()
    with open(inf) as f:
        for line in f:
            line = line.split(";")[1:]
            for book in line:
                if book[-1] == "\n":
                    book = book[:-1]
                if book in res:
                    res[book] += 1
                else:
                    res[book] = 1

    with open(outf, "w") as f:
        for key in res:
            f.write(f"{key} commandé {res[key]}\n")
