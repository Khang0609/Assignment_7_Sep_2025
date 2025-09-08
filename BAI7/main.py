from utils import input_many_int, tim_uoc

def run():
    with open("BAI7/BHHAO.INP.txt", "r") as f:
        list_of_nums = f.readlines()
    list_of_nums.pop(0)
    list_of_nums.extend(input_many_int(list_of_nums[0]))
    list_of_nums.pop(0)
    count = 0
    for i in list_of_nums:
        total_of_digits = sum(map(int, str(i)))
        uoc = tim_uoc(total_of_digits)
        total = sum(uoc)
        if total_of_digits == (int(total) - total_of_digits):
            count += 1
    with open("BAI7/BHHAO.OUT.txt", "w") as f:
        f.write(str(count))