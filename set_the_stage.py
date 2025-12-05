# https://lmcodequestacademy.com/api/static/problems/set-the-stage
import math

t = int(input())

for i in range(t):
    h, w = [int(token) for token in input().split(",")]
    l = [int(token) for token in input().split(",")]
    deck, meter, qmeter = l
    q, w, e = l

    nums = []
    for i in range(h):
        nums += [float(token) for token in input().split(",")]

    nums = [num for num in nums if num != 0]

    dec = [num for num in nums if num < 1]
    for num in dec:
        deck -= num / 0.25
        qmeter -= num / 0.25

    for num in nums:
        if num == 1 and meter > 1:
            meter -= 1
            deck -= 1
        elif num == 1 and meter <= 0 and qmeter >= 4:
            qmeter -= 4
            deck -= 4

        elif num == 1 and meter <= 0 and qmeter < 4:
            meter -= 1
            deck -= 1
        elif num > 1:
            x = math.trunc(num)
            y = num - x
            meter -= x
            qmeter -= y / 0.25
            deck -= x + y
    if qmeter >= 4:
        qmeter -= (qmeter // 4) * 4
        deck += qmeter // 4
        meter += qmeter // 4
    print(deck)
