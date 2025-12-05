#https://lmcodequestacademy.com/api/static/problems/confusing-conversions

def solve(s):
    tokens = s.split()
    
    if tokens[0] == "concatenate":
        return s[12::].replace(" ", ",")
    
    elif tokens[0] == "formatHeight":
        f, i = tokens[1:]
        return f"{([f])}'{i}\""
    
    elif tokens[0] == "formatDate":
        if len(tokens[2]) == 1:
            tokens[2] = tokens[2].rjust(2, "0")
            
        if len(tokens[3]) == 1:
            tokens[3] = tokens[3].rjust(2, "0")
            
        s = tokens[1] + tokens[2] + tokens[3]
        return s
        
n = int(input())

results = [solve(input()) for i in range(n)]

for result in results:
    print(result)