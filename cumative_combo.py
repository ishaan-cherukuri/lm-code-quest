# https://lmcodequestacademy.com/problem/commutative-combo
from itertools import permutations

t = int(input())

for _ in range(t):
    num = int(input().split("=")[1])
    nums = list(map(int, input().split(",")))
    result = set()
    for r in range(1, len(nums) + 1):
        for perm in permutations(nums, r):
            if sum(perm) == num:
                result.add(perm)  

    for perm in sorted(result):
        print("+".join(map(str, perm)))
