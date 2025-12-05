# https://lmcodequestacademy.com/api/static/problems/apollo-13
t = int(input())
for _ in range(t):
    l = list(map(float, input().split()))
    res = []
    for num in l:
        num -= 180
        num %= 360
     
        res.append(f"{num:06.2f}")

    print(" ".join(res))
