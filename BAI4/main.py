import math

def run():
    with open("BAI4/PAIRLCM.INP.txt", "r") as f:
        number = int(f.read())
    list_of_lcms = []
    for a in range(1, number//2 + 1):
        b = number - a
        lcm = math.lcm(a,b)
        list_of_lcms.append(lcm)

    with open("BAI4/PAIRLCM.OUT.txt", "w") as f:
        f.write(str(max(list_of_lcms)))