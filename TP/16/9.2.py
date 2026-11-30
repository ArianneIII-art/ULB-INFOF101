def int_input()-> int| None:
    try:
        return int(input("entre un entier"))
    except:
        return None