# https://lmcodequestacademy.com/api/static/problems/modem-mania

t = int(input())

for i in range(t):
    x = int(input())
    address = []
    for i in range(x):
        address.append([token for token in input().split()])

    res = {}
    for token in address:
        a, b = token
        if a not in res:
            x = set()
            x.add(b)
            res[a] = x
        else:
            res[a].add(b)

    unique = list(set([token[0] for token in address]))
    sorted_ips = sorted(unique, key=lambda ip: list(map(int, ip.split("."))))
    for x in sorted_ips:
        print(f"{x} {len(res[x])}")
