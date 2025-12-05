# https://lmcodequestacademy.com/api/static/problems/drow-lasrever
import string

alphabet = string.ascii_letters
t = int(input())

for _ in range(t):
    s = list(input())
    i = 0
    while i < len(s):
        a = ""
        curr = i

        while curr < len(s) and s[curr] in alphabet:
            a += s[curr]
            curr += 1

        if a:
            reversed_a = a[::-1]
            result = [
                char.upper() if orig.isupper() else char.lower()
                for char, orig in zip(reversed_a, a)
            ]
            s[i:curr] = result

        i = curr + 1 if curr == i else curr
    print("".join(s))
