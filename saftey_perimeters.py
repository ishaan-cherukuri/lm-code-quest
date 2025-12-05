# https://lmcodequestacademy.com/api/static/problems/safety-perimeters

import math


def distance(x, x1, y, y1):
    a = (y - x) ^ 2
    b = (y1 - x1) ^ 2
    return math.sqrt(abs(a + b))


t = int(input())

for i in range(t):
    n = int(input())

    t, t1, d = [int(token) for token in input().split()]

    for i in range(n):
        p = [t, t1]
        q = [int(token) for token in input().split()]

        res = math.dist(p, q)
        if res > d:
            print(f"({q[0]},{q[1]}) SAFE")
        else:
            print(f"({q[0]},{q[1]}) DANGER")
