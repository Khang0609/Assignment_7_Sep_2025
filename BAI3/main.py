from utils import input_many_int

def run():
    with open("BAI3/Chinhphuong.INP.txt", "r") as f:
        list_of_nums = input_many_int(f.read())
    list_of_even_perfect_square = []
    for num in list_of_nums:
        number = num
        if number % 2 != 0:
            continue
        sqr_number = pow(number, 1/2)
        rounding = round(sqr_number,0)
        if sqr_number == rounding:
            list_of_even_perfect_square.append(str(number))

    with open("BAI3/Chinhphuong.OUT.txt", "w") as f:
        f.write(" ".join(list_of_even_perfect_square))
