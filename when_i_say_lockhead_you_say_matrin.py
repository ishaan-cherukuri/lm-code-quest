# https://lmcodequestacademy.com/api/static/problems/when-i-say-lockheed-you-say-martin

n = int(input())
results = []

for i in range(n):
    num = int(input())
    if num % 3 == 0 and num % 7 == 0:
        results.append("LOCKHEEDMARTIN")

    elif num % 3 == 0:
        results.append("LOCKHEED")

    elif num % 7 == 0:
        results.append("MARTIN")

    else:
        results.append(num)

for result in results:
    print(result)
