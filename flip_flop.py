# https://lmcodequestacademy.com/api/static/problems/flip-flop

n = int(input())

result = []
for i in range(n):
    row, col = [int(token) for token in input().split()]
    nums = []

    for j in range(row):
        num = []
        for token in input().split(","):
            if token == "":
                num.append(0)

            else:
                num.append(int(token))

        nums.append(num)

    for c in range(col):
        s = ""
        for r in range(row):
            s += f"{nums[r][c]},"

        result.append(s[:-1].replace("0", ""))

for res in result:
    print(res)
