# https://lmcodequestacademy.com/api/static/problems/go-for-two

n = int(input())
decisions = {
    -15: 2,
    -14: 1,
    -13: 2,
    -12: 1,
    -11: 2,
    -10: 2,
    -9: 1,
    -8: 2,
    -7: 1,
    -6: 1,
    -5: 2,
    -4: 2,
    -3: 1,
    -2: 2,
    -1: 1,
    0: 1,
    1: 2,
    2: 1,
    3: 1,
    4: 1,
    5: 2,
    6: 1,
    7: 1,
    8: 1,
    9: 1,
    10: 1,
    11: 1,
    12: 2,
}

results = []
for i in range(n):
    team, opponent = [int(token) for token in input().split()]
    score = team - opponent

    if score not in decisions:
        results.append(1)

    else:
        results.append(decisions[score])

for result in results:
    print(result)
