#https://lmcodequestacademy.com/api/static/problems/hidden-in-plain-sight

t = int(input())

for i in range(t):
    x = int(input())

    result = ""
    for i in range(x):
        s, num = input().split("|")
        num = int(num)
        result += s[num]
        
    print(result)