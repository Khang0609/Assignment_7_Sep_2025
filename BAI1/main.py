from utils import input_many_string

def run():
    with open("BAI1/BAI1.INP.txt", "r") as f:
        list_of_passwords = input_many_string(f.read())
    for password in list_of_passwords:
        seen = set(password)
        with open("BAI1/BAI1.OUT.txt", "w") as f:
            f.write(f"{len(seen)}\n")