# https://lmcodequestacademy.com/api/static/problems/swap-c-trade-study

t = int(input())

for i in range(t):
    n = int(input())

    curr = [int(token) for token in input().split()]
    id = curr[0]
    tobeat = sum(curr[1::])

    for i in range(n):
        nums = [int(token) for token in input().split()]

        if sum(nums[1::]) <= float(f"{(tobeat * 0.8):.3f}"):
            tobeat = sum(nums[1::])
            id = nums[0]

    print(f"{id} {tobeat}")
