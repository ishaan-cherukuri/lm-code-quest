# https://lmcodequestacademy.com/api/static/problems/anti-asteroid-weapon
n = int(input())
result = []
for i in range(n):
    t = int(input())
    locations = []
    for i in range(t):
        s = input()
        point = [int(token) for token in s.split()]
        locations.append(point)

    sorted_locations = sorted(
        locations, key=lambda point: ((point[1] ** 2) + (point[0] ** 2))
    )

    for sorted_location in sorted_locations:
        result.append(sorted_location)

for res in result:
    print(f"{res[0]} {res[1]}")
