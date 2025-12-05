# https://lmcodequestacademy.com/api/static/problems/robot-petsitter

n = int(input())

results = []
for i in range(n):
    point = [0, 0]
    for letter in input():
        if letter == "L":
            point[0] -= 1

        elif letter == "R":
            point[0] += 1

        elif letter == "U":
            point[1] += 1

        else:
            point[1] -= 1

    if point == [0, 0]:
        results.append("TRUE")

    else:
        results.append("FALSE")

for result in results:
    print(result)
