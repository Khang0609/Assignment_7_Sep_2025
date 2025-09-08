from utils import input_many_int, tim_uoc

def run():
    result = []
    with open("BAI6/DIVISOR.INP.txt", "r") as f:
        list_of_nums = input_many_int(f.read())
    for i in list_of_nums:
        uoc = tim_uoc(i)
        result.append("CHAN\n" if len(uoc)%2 == 0 else "LE\n")
    with open("BAI6/DIVISOR.OUT.txt", "w") as f:
        f.write("".join(result))