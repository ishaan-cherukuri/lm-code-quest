#https://lmcodequestacademy.com/api/static/problems/dna-storage

t = int(input())

for i in range(t):
    seq = input()

    s = ""
    for letter in seq:
        if letter == "C":
            s += "1"

        elif letter == "G":
            s += "1"

        elif letter == "A":
            s += "0"
        
        elif letter == "T":
            s += "0"

    result = ""
    for sub in [s[j: j + 7] for j in range(0, len(s), 7)]:
        result += chr(int(sub, 2))
    
    print(result)
