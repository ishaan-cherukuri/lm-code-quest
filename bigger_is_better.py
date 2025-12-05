#https://lmcodequestacademy.com/api/static/problems/bigger-is-better

t = int(input())

result = []
for i in range(t):
    total = -1
    nums = [int(token) for token in input().split()]
    for num in nums:
        if num > total:
            total = num
    result.append(total)
    
for res in result:
    print(res)