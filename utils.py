def input_many_int(string: str) -> list:
    return list(map(int, string.split()))

def input_many_string(string: str) -> list:
    return list(map(str, string.split()))

def prime_factors(n: int) -> dict:
    factors = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors

def tim_uoc(number: int) -> set:
    list_of_aliquotes = set()
    for i in range(1, int(round(pow(number,1/2), 0)) + 1):
        if number%i == 0:
            list_of_aliquotes.add(i)
            list_of_aliquotes.add(number/i)
    return list_of_aliquotes