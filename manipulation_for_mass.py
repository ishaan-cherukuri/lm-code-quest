# https://lmcodequestacademy.com/api/static/problems/manipulation-for-mass

n = int(input())

results = []
for i in range(n):
    density, volume = [float(token) for token in input().split()]
    mass = density * volume

    results.append("{:.2f}".format(mass))

for result in results:
    print(result)
