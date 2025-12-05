# https://lmcodequestacademy.com/api/static/problems/whack-a-mole

n = int(input())

results = []
for i in range(n):
    s = ""
    letters = input().replace(" ", "")
    for j in range(9):
        if letters[j] == "M":
            s += f"{j + 1} "

    results.append(s[:-1:])

for result in results:
    print(result)
