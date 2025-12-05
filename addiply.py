# https://lmcodequestacademy.com/api/static/problems/addiply

n = int(input())
x = []
for i in range(n):
    k = [int(token) for token in input().split()]
    x.append([k[0] + k[1], k[0] * k[1]])
for i in x:
    print(i[0], i[1])