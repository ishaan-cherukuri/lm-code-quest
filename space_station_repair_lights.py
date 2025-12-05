# https://lmcodequestacademy.com/api/static/problems/space-station-repair-lights
import itertools

t = int(input())

colors = ["off", "red", "green", "blue"]
x = {"off": 0, "red": 1, "green": 2, "blue": 3}
res = {}
for token in list(itertools.permutations(colors, 2)):
    a = token[0]
    b = token[1]
    res[(x[a] * 4 + x[b])] = f"{a} {b}"
res[0] = "off off"
res[5] = "red red"
res[10] = "green green"
res[15] = "blue blue"
for i in range(t):
    a, b, c, d = [(token) for token in input().split()]
    total = 0

    if a == "BROKEN":
        total += 8
    if b == "BROKEN":
        total += 4
    if c == "BROKEN":
        total += 2
    if d == "BROKEN":
        total += 1
    print(res[total])
