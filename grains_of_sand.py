#https://lmcodequestacademy.com/api/static/problems/grains-of-sand

t = int(input())

result = []
for i in range(t):
    total = 0
    n = int(input())
    for i in range(n):
        total += int(input())

    result.append(total)

for res in result:
    print(res)