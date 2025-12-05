# https://lmcodequestacademy.com/api/static/problems/is-there-an-echo-in-here

n = int(input())

results = []
for i in range(n):
    s = input()
    results.append(s)
    results.append(s)

for result in results:
    print(result)
