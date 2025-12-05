import math


def lockheed_rounding(n, d=0):
    multiplier = 10**d
    rounded_abs_num = math.floor(abs(n) * multiplier + 0.5) / multiplier
    return math.copysign(rounded_abs_num, n)


n = int(input())

for i in range(n):
    num = int(input())
    tax = 0
    if 0 <= num <= 11000:
        tax = 0.1
    if 11001 <= num <= 44725:
        tax = 0.12
    if 44726 <= num <= 95375:
        tax = 0.22
    if 95376 <= num <= 182100:
        tax = 0.24
    if 182101 <= num <= 231250:
        tax = 0.32
    if 231251 <= num <= 578125:
        tax = 0.35
    if num > 578126:
        tax = 0.37

    res = lockheed_rounding(num * tax)
    print(f"{res:.0f}")
