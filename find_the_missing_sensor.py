# https://lmcodequestacademy.com/api/static/problems/find-the-missing-sensor

n = int(input())

results = []
for i in range(n):
    t = int(input())
    nums = sorted([int(token) for token in input().split()])
    max_num = nums[-1]
    if max_num != t:
        results.append(t)
    else:
        results.append(list(set(list(range(1, max_num))) - set(nums))[0])

for result in results:
    print(result)
