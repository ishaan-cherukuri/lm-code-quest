#https://lmcodequestacademy.com/api/static/problems/caught-speeding

n = int(input())

result = []
for i in range(n):
    speed, birthday = [token for token in input().split()]
    
    speed = int(speed)
    if birthday[0] == "f":
        birthday = False
    else:
        birthday = True
    
    if birthday == True and speed <= 65:
        result.append("no ticket")

    elif birthday == True and 66 <= speed <= 85:
        result.append("small ticket")

    elif birthday == True and speed >= 86:
        result.append("big ticket")

    elif birthday == False and speed <= 60:
        result.append("no ticket")

    elif birthday == False and 61 <= speed <= 80:
        result.append("small ticket")

    elif birthday == False and speed >= 81:
        result.append("big ticket")

for res in result:
    print(res)
    