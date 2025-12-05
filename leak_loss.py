# https://lmcodequestacademy.com/api/static/problems/leak-loss

import math


def lockheed_rounding(n, d=0):
    multiplier = 10**d
    rounded_abs_num = math.floor(abs(n) * multiplier + 0.5) / multiplier
    return math.copysign(rounded_abs_num, n)


n = int(input())

for i in range(n):
    volume_of_pool, rate_of_fill, rate_of_leak = [
        float(token) for token in input().split()
    ]

    answer = (volume_of_pool / (rate_of_fill - rate_of_leak)) * rate_of_leak
    rounded_answer = lockheed_rounding(answer, 0)

    
    print(f"{(lockheed_rounding(rounded_answer)):.0f}")
