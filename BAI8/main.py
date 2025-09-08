import math
from utils import input_many_int, tim_uoc, prime_factors

def exponent_in_factorial(a: int, p: int) -> int:
    exp = 0
    power = p
    while power <= a:
        exp += a // power
        power *= p
    return exp

def run():
    with open("BAI8/SOMU.INP.txt", "r") as f:
        list_of_nums = f.readlines() 
        list_of_nums.pop(0)
    list_of_twos = []
    answers = []
    for num in list_of_nums:
        list_of_twos.append(input_many_int(num))
    for i in list_of_twos:
        k_factors = prime_factors(i[1])
        limits = []
        for p, e in k_factors.items():
            exp_p = exponent_in_factorial(i[0], p)
            limits.append(exp_p // e)
        answers.append(str(min(limits) if limits else 0))
    with open("BAI8/SOMU.OUT.txt", "w") as f:
        f.write("\n".join(answers))
