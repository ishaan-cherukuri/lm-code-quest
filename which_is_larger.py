# https://lmcodequestacademy.com/api/static/problems/which-is-larger
from functools import cmp_to_key


def compare(x, y):
    if x + y > y + x:
        return -1
    elif x + y < y + x:
        return 1
    else:
        return 0


t = int(input())

for _ in range(t):

    nums = [token for token in input().split()]
    nums.sort(key=cmp_to_key(compare))

    print("".join(nums))
