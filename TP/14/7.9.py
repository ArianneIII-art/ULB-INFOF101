def miroir(n: int)-> int:
    if n // 10 == 0:
        return n
    elif n // 100 == 0:
        return ((n % 10)*10) + (n // 10)
    else:
        first_digit = n
        i = 0
        while first_digit > 10:
            first_digit = first_digit // 10
            i += 1

        middle = n - (first_digit * 10**i)
        middle = middle // 10

        last = n%10

        return last*10**i + miroir(middle)*10 + first_digit
