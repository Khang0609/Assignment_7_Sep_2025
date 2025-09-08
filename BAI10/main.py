from utils import input_many_int
from math import comb

def run():
    with open("BAI10/DIV3.INP.txt", "r") as f:
        raw = f.readlines()
    number_of_int = int(raw[0])
    nums = input_many_int(raw[1])
    if len(nums) > number_of_int:
        print("The number of int does not fit!")
        return
    c0, c1, c2 = 0, 0, 0
    for num in nums:
        if num % 3 == 0:
            c0 += 1
        elif num % 3 == 1:
            c1 += 1
        elif num % 3 == 2:
            c2 += 1
    result = comb(c0, 2) + c1*c2
    with open("BAI10/DIV3.OUT.txt", "w") as f:
        f.write(str(result))