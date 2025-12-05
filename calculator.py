# https://lmcodequestacademy.com/api/static/problems/calculator
import math

n = int(input())

result = []
for i in range(n):
    pos1, op, pos2 = [token for token in input().split()]
    pos1 = int(pos1)
    pos2 = int(pos2)
    if op == "+":
        result.append(
            f"{math.ceil((pos1 + pos2) * 10) / 10} {math.ceil((pos2 + pos1) * 10) / 10}"
        )
    elif op == "*":
        result.append(
            f"{math.ceil((pos1 * pos2) * 10) / 10} {math.ceil((pos2 * pos1) * 10) / 10}"
        )
    elif op == "-":
        result.append(
            f"{math.ceil((pos1 - pos2) * 10) / 10} {math.ceil((pos2 - pos1) * 10) / 10}"
        )
    else:
        result.append(
            f"{math.ceil((pos1 / pos2) * 10) / 10} {math.ceil((pos2 / pos1) * 10) / 10}"
        )

for res in result:
    print(res)
