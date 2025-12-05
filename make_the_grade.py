# https://lmcodequestacademy.com/api/static/problems/make-the-grade
import math


def lockheed_rounding(n, d=0):
    multiplier = 10**d
    rounded_abs_num = math.floor(abs(n) * multiplier + 0.5) / multiplier
    return math.copysign(rounded_abs_num, n)


def grade(grade):
    if 90 <= grade:
        return "A"
    elif 80 <= grade < 90:
        return "B"
    elif 70 <= grade < 80:
        return "C"
    elif 60 <= grade < 70:
        return "D"
    else:
        return "F"


t = int(input())

for _ in range(t):
    n, x = [token for token in input().split()]
    n = int(n)

    for i in range(n):
        name, y = [token for token in input().split()]
        res = (sum([1 for a, b in zip(x, y) if a == b]) / len(x)) * 100
        print(f"{name} {lockheed_rounding(res, 1)}% {grade(res)}")
