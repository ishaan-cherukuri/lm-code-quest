t = int(input())
for i in range(t):
    labels = {0: "Name", 1: "Age", 2: "Instagram", 3: "Twitter", 4: "Phone", 5: "Email"}
    n = int(input())
    txt = input()[1:-1].split(",")
    names = [input() for i in range(n)]
    y = len(txt)
    for i in range(y):
        x = txt[i]
        try:
            x = x.replace("[", "", -1)
        except:
            pass
        try:
            x = x.replace("]", "", -1)
        except:
            pass
        txt[i] = x
    res = []
    index = 0
    l = []
    while index != y:

        if index % n == 0:
            res.append(l)
            l = []
        l.append(txt[index])
        index += 1

    res = res[1::]
    res.append(l)
    for i in range(n):
        for j in range(6):
            print(f"{labels[j]}: {res[j][i]}")
