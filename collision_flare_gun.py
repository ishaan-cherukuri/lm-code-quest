# https://lmcodequestacademy.com/api/static/problems/collision-flare-gun

t = int(input())

for i in range(t):
    nums = [float(token) for token in input().split(",")]
    v1 = nums[0]
    m1 = nums[1]
    v2 = nums[2]
    m2 = nums[3]
    res = m1 * v1 + m2 * v2
    print(f"{res / (m1 + m2) :.2f}")
