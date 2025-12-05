# https://lmcodequestacademy.com/api/static/problems/caesar-cipher
import string


def right_shift(x, shift):
    return x[shift::] + x[:shift]


t = int(input())

for i in range(t):
    shift = int(input())
    text = input()

    alphabet = {
        x: y
        for x, y in zip(
            right_shift(string.ascii_lowercase, shift), string.ascii_lowercase
        )
    }
    alphabet[" "] = " "

    res = ""
    for token in text:
        res += alphabet[token]

    print(res)
