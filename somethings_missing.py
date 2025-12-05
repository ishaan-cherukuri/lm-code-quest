# https://lmcodequestacademy.com/api/static/problems/sometings-missing

n = int(input())

results = []
for i in range(n):
    word, index = [token for token in input().split()]
    index = int(index)
    start = word[:index:]
    end = word[index + 1 : :]
    results.append(start + end)

for result in results:
    print(result)
