from random import randint

def deviner_nombre(nombre: int | None = None):
    pseudo = input("Pseudo : ")
    if nombre is None:
        nombre = randint(1,100)

    user_input = int(input(">>> "))
    i = 1

    while user_input != nombre:
        if user_input < nombre:
            print("trop petit")
        else:
            print("trop grand")

        user_input = int(input(">>> "))
        i += 1

    with open("./TP/15/score.txt", "a") as f:
        s = f"{pseudo}:{i}\n"
        print(s)
        print(f.write(s))
    print(f"trouve, le nbr étais {nombre}")
