t = int(input())

a = int(input())
u = [int(token) for token in input().split()]
b = int(input())
l = [int(token) for token in input().split()]
s = ""

try:
    while True:
        s += input()
except:
    pass


upper_case = ""
for token in s:
    if token.isupper():
        upper_case += token
    elif token == "-":
        upper_case += " "

lower_case = ""
for token in s:
    if token.islower():
        lower_case += token
    elif token == "=":
        lower_case += " "


pos = 0
for token in u:
    print(upper_case[pos : pos + token].strip())
    pos += token

print()

pos = 0
for token in l:
    print(lower_case[pos : pos + token].strip())
    pos += token
