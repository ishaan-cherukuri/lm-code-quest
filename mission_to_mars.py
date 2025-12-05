# https://lmcodequestacademy.com/api/static/problems/mission-to-mars
import math


def lockheed_rounding(n, d=0):
    multiplier = 10**d
    rounded_abs_num = math.floor(abs(n) * multiplier + 0.5) / multiplier
    return math.copysign(rounded_abs_num, n)


t = int(input())

for i in range(t):
    x, y = [float(token) for token in input().split()]
    min = (x * 1000000) / y
    days = int(min // 24)
    hours = int(min % 24)
    minutes_int = ((min % 24) % hours) * 60
    if str(minutes_int).endswith("999999999997726"):
        minutes = int(lockheed_rounding(minutes_int))
        seconds = 0
    else:
        minutes = int(minutes_int)
        seconds = int(lockheed_rounding((minutes_int % minutes) * 60))
    print(
        f"Time to Mars: {days} days, {hours} hours, {minutes} minutes, {seconds} seconds"
    )
