def calculer(path: str)-> float:
    with open(path) as f:
        lines = [i[:-1] if i[-1] == "\n" else i for i in f.readlines()]

        if len(lines) != 3:
            raise ValueError()

        if not(lines[1] in ["+","-","/","*"]):
            raise NotImplementedError()

        for i in range(0,3,2):
            try:
                int(lines[i])
            except:
                lines[i] = "0"

        try:
            return eval("".join(lines))
        except ArithmeticError:
            return float("nan")
