# https://lmcodequestacademy.com/api/static/problems/pass-fail

n = int(input())

results = []
for i in range(n):
    n = int(input())

    if n >= 70:
        results.append("PASS")

    else:
        results.append("FAIL")

for result in results:
    print(result)
