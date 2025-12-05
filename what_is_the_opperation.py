# https://lmcodequestacademy.com/api/static/problems/what-is-the-operation

n = int(input())

for i in range(n):
    num1, num2, result = [int(token) for token in input().split()]
    if num1 + num2 == result:
        print("Addition")

    elif num1 - num2 == result:
        print("Subtraction")

    elif num1 * num2 == result:
        print("Multiplication")

    elif num1 // num2 == result:
        print("Division")
    else:
        print("Modulo")
