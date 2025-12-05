# https://lmcodequestacademy.com/api/static/problems/halves-and-doubles

t = int(input())

for i in range(t):
    m1, m2 = [int(token) for token in input().split()]
    o1, o2 = m1, m2
    total = 0
    prev = 0
    while m1 > 0:
        total += m2
        stars = 0
        if prev % 2 == 1:
            stars += 1
        if m1 % 2 == 0:
            stars += 3
        if stars == 0:
            print(m1, m2)
        elif stars == 1:
            print(f"{m1}* {m2}")
        elif stars == 3:
            print(f"{m1} {m2} ***")
        else:
            print(f"{m1}* {m2} ***")
        prev = m1
        m1 = m1 // 2
        m2 *= 2
    print(o1 * o2)
