# https://lmcodequestacademy.com/api/static/problems/roll-for-initiative

t = int(input())

for i in range(t):
    results = []
    c, p = [int(token) for token in input().split()]

    cname = []
    pname = []
    catts = []
    patts = []

    for i in range(c):
        s = input().split()
        cname.append(s[0])
        y = {}
        y[s[0]] = s[1::]
        catts.append(y)

    for i in range(c):
        s = input().split()
        pname.append(s[0])
        z = {}
        z[s[0]] = [int(token) for token in s[1::]]
        patts.append(z)

    for name in cname:
        if name not in pname:
            continue
        #else:
            #a = catts[]


