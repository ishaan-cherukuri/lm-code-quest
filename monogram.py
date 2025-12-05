#https://lmcodequestacademy.com/api/static/problems/monogram

n = int(input())

results = []
for i in range(n):

    t = int(input())

    for j in range(t):
        first, middle, last = [token for token in input().split()]

        s1 = first[0].upper()
        s2 = last[0].upper()
        s3 = middle[0].upper()

        results.append(f"{s1}{s2}{s3}")

for result in results:
    print(result)