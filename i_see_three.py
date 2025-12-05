# https://lmcodequestacademy.com/api/static/problems/i-see-three

n = int(input())

results = []
for i in range(n):
    count = {}

    for num in [int(token) for token in input().split()]:
        if num not in count:
            count[num] = 1
        elif num in count:
            count[num] += 1
    if 3 in list(count.values()):
        results.append("TRUE")
    else:
        results.append("FALSE")

for result in results:
    print(result)
