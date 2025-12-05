#https://lmcodequestacademy.com/api/static/problems/sort-numbers

n = int(input())

result = []
for i in range(n):
    nums = sorted([int(token) for token in input().split(",")])
    result.append(",".join([str(num)for num in nums]))
        
    
for res in result:
    print(res)