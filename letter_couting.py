#https://lmcodequestacademy.com/api/static/problems/letter-counting

n = int(input())

for result in  [len(input()) + 1 for i in range(n)]:
    print(result)
