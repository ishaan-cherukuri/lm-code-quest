# https://lmcodequestacademy.com/api/static/problems/what-triangle-is-this

n = int(input())

results = []

triangles = {1: "Equilateral", 2: "Isosceles", 3: "Scalene"}
for i in range(n):
    s1, s2, s3 = [int(token) for token in input().split(",")]

    if s1 + s2 <= s3 or s1 + s3 <= s2 or s2 + s3 <= s1:
        results.append("Not a Triangle")
    else:
        results.append(triangles[len(set([s1, s2, s3]))])

for result in results:
    print(result)
