#https://lmcodequestacademy.com/api/static/problems/location-sortation

n = int(input())

for result in sorted([input() for i in range(n)]):
    print(result)