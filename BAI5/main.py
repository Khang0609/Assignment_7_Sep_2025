from utils import input_many_int

def run():
    with open("BAI5/DEMGAO.INP.txt", "r") as f:
        list_of_nums = input_many_int(f.read())

    count = []

    k = list_of_nums[2]
    a, b = list_of_nums[0], list_of_nums[1]
    mutiply = 1

    while True:
        if k*mutiply > b:
            break
        if k*mutiply < a:
            mutiply+=1
            continue
        count.append(k*mutiply)
        mutiply+=1
    with open("BAI5/DEMGAO.OUT.txt", "w") as f:
        f.write(str(len(count)))
