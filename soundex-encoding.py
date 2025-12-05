group1 = ["b","f","p","v"]
group2 = ["c","g","j","k","q","s","x","z"]
group3 = ["d","t"]
group4 = ["l"]
group5 = ["m", "n"]
group6 = ["r"]
wild = ["h", "w"]
vowels = ["a", "e", "i", "o", "u"]

def get_group(letter: str):
    if letter in group1:
        return 1
    if letter in group2:
        return 2
    if letter in group3:
        return 3
    if letter in group4:
        return 4
    if letter in group5:
        return 5
    if letter in group6:
        return 6


cases = int(input())
for case in range(cases):
    print("OUTPUT")
    names = int(input())
    for n in range(names):
        name = input()
        for x in name:
            group = get_group(x)
            if group:
                if get_group(x) == group or x in wild:
                    name = name.replace(x, "", 1)
                else:
                    break
        for x in name[1:len(name)]:
            if x in vowels:
                name = name.replace(x, "", 1)
        for x in name[1:len(name)]:
            name = name.replace(x, str(get_group(x)), 1)
        nums = 0
        for x in name:
            if x.isnumeric():
                nums += 1
        if nums == 3:
            for x in range(3-nums):
                name.append("3")
        print(name)
                    