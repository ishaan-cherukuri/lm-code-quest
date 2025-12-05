n = int(input())

result = []
for i in range(n):

    num = int(input())

    if num % 2 == 0:
        result.append("EVEN")
        
    else:
        result.append("ODD")
        
for res in result:
    print(res)