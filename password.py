# https://lmcodequestacademy.com/api/static/problems/padollardollarw0rd
def solve(password):

    if len(password) < 8:
        return "INVALID"
    
    one = False
    two = False
    three = False
    four = False
    
    for token in password:
        if token.isupper():
            one = True
        if token.islower():
            two = True
        if token.isdigit():
            three = True
        if token.isalnum():
            four = True
    if not all([one, two, three, four]):
        return "INVALID"
    if not all([password.count(token) <= 2 for token in password]):
        return "INVALID"
    
    return "VALID"


t = int(input())

for i in range(t):
    print(solve(input()))
