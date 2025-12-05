import math

def round_decimal(places, num):
    num *= 10**places
    num += 0.5
    num = math.floor(num)
    return num * (10 ** (0 - places))


def check1(a, b):
    try:
        float(a)
    except:
        return "Invalid Dividend"
    return check2(a, b)


def check2(a, b):
    try:
        float(b)
    except:
        return "Invalid Divisor"
    return check3(a, b)


def check3(a, b):
    try:
        float(a) / float(b)
    except:
        return "Divide By Zero"
    res = float(a) / float(b)
    return f"{res:.1f}"


t = int(input())

for i in range(t):
    a, b = [token for token in input().split()]

    print(check1(a, b))
