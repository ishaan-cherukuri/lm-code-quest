#https://lmcodequestacademy.com/api/static/problems/phonebook

def solve(s, method):
    g1 = s[:3:]
    g2 = s[3:6:]
    g3 = s[6::]
    if method == "PARENTHESES":
        return f"({g1}) {g2}-{g3}"
    
    elif method == "DASHES":
        return f"{g1}-{g2}-{g3}"
    
    else:
        return f"{g1}.{g2}.{g3}"

n = int(input())

results = []
for i in range(n):
    s = input()
    num = s[:10:]
    method = s[11::]
    results.append(solve(num, method))

for result in results:
    print(result)