# https://lmcodequestacademy.com/api/static/problems/the-good-ship-input

t = int(input())

for i in range(t):
    x, y = [int(token) for token in input().split()]
    ship_inputs = {input() for i in range(x)}
    computer_inputs = {input() for i in range(y)}
    for _ in sorted(ship_inputs - computer_inputs):
        print(_)
