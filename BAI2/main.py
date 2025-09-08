def run():
    counting = []
    count = 0
    with open("BAI2/STREAK.INP.txt", "r") as f:
        list_of_states = f.readlines()
    list_of_states.pop(0)
    for state in list_of_states:
        if state == "ONLINE\n" or state == "ONLINE":
            count += 1
        else:
            counting.append(count)
            count = 0
    counting.append(count)
        
    with open("BAI2/STREAK.OUT.txt", "w") as f:
        f.write(str(max(counting)))