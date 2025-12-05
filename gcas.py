# https://lmcodequestacademy.com/api/static/problems/gcas

t = int(input())

for i in range(n):
    n = int(input())
    times = []
    for j in range(n):
        times.append([int(token) for token in input().split(",")])

    for k in range(n - 1):
        x, y = times[i]
        if y < times[k + 1][0]:
            print("PULL UP")

        elif k == 0 and x <= 500:
            print("Low Altitude")

        elif x - times[k - 1] <= 500:
            print("Low Altitude")

        else:
            print("ok")
