from utils import input_many_int, prime_factors
import math

def run():
    with open("BAI9/CDIV.INP.txt", "r") as f:
        raw = f.readlines()
    number_of_int = int(raw[0])
    nums = input_many_int(raw[1])
    if len(nums) > number_of_int:
        print("The number of int does not fit!")
        return
    max_num = max(nums)
    count = [0] * (max_num + 1)
    for num in nums:
        count[num] += 1

    result = 1
    found = False
    for d in range(max_num, 0, -1):
        multiples = 0
        # count how many numbers divisible by d
        for m in range(d, max_num + 1, d):
            multiples += count[m]
            if multiples >= 2:
                result = d
                found = True
                break
        if found:
            break
        
    with open("BAI9/CDIV.OUT.txt", "w") as f:
        f.write(str(result))