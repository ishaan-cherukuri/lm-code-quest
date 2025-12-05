#https://lmcodequestacademy.com/api/static/problems/mirror-mirror

n = int(input())

for result in [input()[::-1] for i in range(n)]:
    print(result)
    