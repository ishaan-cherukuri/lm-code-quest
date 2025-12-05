t = int(input())

for i in range(t):
    w, h = [int(token) for token in input().split()]
    s = input().split(" ")
    total = 0
    breaks = 1
    res = ""
    for token in s:
        total += len(token)
        if total <= w:
            res += f"{token} "
            total += 1
        elif len(token) > w:
            breaks = float("inf")
            break
        else:
            res = res[:-1:]
            breaks += 1
            res += f"\n{token} "
            total = len(token) + 1
    if breaks <= h:
        print(res[:-1:])
    else:
        pass
        print("WILL NOT FIT")
