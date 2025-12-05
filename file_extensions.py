#https://lmcodequestacademy.com/api/static/problems/file-extensions

n = int(input())

results = {}
for i in range(n):
    s = input().split(".")[1]
    
    if s not in results:
        results[s] = 1
    else:
        results[s] += 1
    
for k, v in results.items():
    print(f"{k} {v}")