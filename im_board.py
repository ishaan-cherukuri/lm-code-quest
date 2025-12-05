# https://lmcodequestacademy.com/api/static/problems/im-board

n = int(input())

results = []
for i in range(n):
    num = int(input())

    for i in range(num):
        results.append(" ".join(["#"] * num))

for res in results:
    print(res)
