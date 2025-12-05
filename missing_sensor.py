# https://lmcodequestacademy.com/problem/find-the-missing-sensor

t = int(input())

results = []
for i in range(t):
    n = int(input())
    nums = [int(token) for token in input().split()]
    set1 = {i for i in range(1, n + 1)}

    for num in set1 - set(nums):
        results.append(num)

for result in results:
    print(result)
