# https://lmcodequestacademy.com/api/static/problems/dollar-bill-poker
def everything_but_string(x):
    count = {i: 0 for i in range(1, 10)}
    for token in x:
        if token == "0":
            continue
        num = int(token)
        count[num] = x.count(token)

    pair = 0
    three = False
    four = False
    five = False
    for v in count.values():
        if v == 2:
            pair += 1
        if v == 3:
            three = True
        if v == 4:
            four = True
        if v == 5:
            five = True
    if five:
        return 7
    if four:
        return 6
    if three and pair >= 1:
        return 5
    if three:
        return 3
    if pair >= 2:
        return 2
    if pair == 1:
        return 1
    return 0


def straight(x):
    for token in x:
        num = int(token)
        if num > 5 or num == 0:
            continue
        else:
            if all(
                [
                    l in x
                    for l in [str(num + 1), str(num + 2), str(num + 3), str(num + 4)]
                ]
            ):
                return 4
    return 0


hands = {
    1: "PAIR",  # Good
    2: "TWO PAIR",  # Good
    3: "THREE OF A KIND",  # Good
    4: "STRAIGHT",  # Good
    5: "FULL HOUSE",  # Good
    6: "FOUR OF A KIND",  # Good
    7: "FIVE OF A KIND",  # Good
}

n = int(input())

for i in range(n):
    s = input()

    a = everything_but_string(s)
    b = straight(s)

    if a == 0 and b == 0:
        print(f"{s} = {sorted(s)[-1]}")
    else:
        print(f"{s} = {hands[max(a, b)]}")
