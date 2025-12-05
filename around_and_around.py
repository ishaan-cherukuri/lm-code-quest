import math


def lockheed_rounding(n, d=0):
    multiplier = 10**d
    rounded_abs_num = math.floor(abs(n) * multiplier + 0.5) / multiplier
    return math.copysign(rounded_abs_num, n)


t = int(input())

for i in range(t):
    altitude = int(input())
    orbital_radius = (40075 / (2 * math.pi)) + altitude
    orbit_distance = 2 * math.pi * orbital_radius

    result = lockheed_rounding(orbit_distance, 1)
    print(f"{result:.1f}")
