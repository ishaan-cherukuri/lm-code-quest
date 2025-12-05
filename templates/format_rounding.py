import math



def lockheed_rounding(n, d=0):
    multiplier = 10**d
    rounded_abs_num = math.floor(abs(n) * multiplier + 0.5) / multiplier
    return math.copysign(rounded_abs_num, n)


# Use decimal formater (0 >> round to nearest integer)
