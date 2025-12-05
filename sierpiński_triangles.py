# https://lmcodequestacademy.com/api/static/problems/sierpinskis-triangle
import math


def lockheed_rounding(n, d=0):
    multiplier = 10**d
    rounded_abs_num = math.floor(abs(n) * multiplier + 0.5) / multiplier
    return math.copysign(rounded_abs_num, n)


def form(w):
    return (math.sqrt(3) / 4) * w**2


t = int(input())

for i in range(t):
    w, n = [float(token) for token in input().split()]
    if n == 0:
        print(f"1 {form(w) :.2f}")

    elif n == 1:
        print(f"3 {form(w / 2) * 3 :.2f}")

    else:
        i = int(3**n)
        s = lockheed_rounding(form(w / n**2) * i, 2)
        print(f"{i} {lockheed_rounding(s, 2)}")
