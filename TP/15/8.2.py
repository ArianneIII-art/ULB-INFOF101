def calculer_depenses(fichier: str, colonne: str, valeur: str):
    with open(fichier) as f:
        res = 0
        first_line = f.readline()
        if first_line[-1] == '\n':
            first_line = first_line[:-1]
        first_line = first_line.split(',')
        column_to_extract = -1
        column_montant = -1

        for index, elem in enumerate(first_line):
            if elem == colonne:
                column_to_extract = index
            if elem == "montant":
                column_montant = index

        if column_to_extract == -1 or column_montant == -1:
            raise Exception("collonne donné non défnis dans le header du csv")

        for line in f:
            if line[-1] == '\n':
                line = line[:-1]
            line = line.split(',')

            if line[column_to_extract] == valeur:
                res += float(line[column_montant])

        return res
