# https://lmcodequestacademy.com/problem/charlie-quebec

nato_alphabet = {
    "A": "Alpha",
    "B": "Bravo",
    "C": "Charlie",
    "D": "Delta",
    "E": "Echo",
    "F": "Foxtrot",
    "G": "Golf",
    "H": "Hotel",
    "I": "India",
    "J": "Juliet",
    "K": "Kilo",
    "L": "Lima",
    "M": "Mike",
    "N": "November",
    "O": "Oscar",
    "P": "Papa",
    "Q": "Quebec",
    "R": "Romeo",
    "S": "Sierra",
    "T": "Tango",
    "U": "Uniform",
    "V": "Victor",
    "W": "Whiskey",
    "X": "Xray",
    "Y": "Yankee",
    "Z": "Zulu",
}

n = int(input())

results = []
for i in range(n):
    t = int(input())

    for i in range(t):
        s = ""
        words = input().upper().split()
        codes = []
        for word in words:
            codes.append("-".join([nato_alphabet[letter] for letter in word]))

        results.append(" ".join(codes))

for result in results:
    print(result)
