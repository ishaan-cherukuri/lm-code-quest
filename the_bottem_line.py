# https://lmcodequestacademy.com/api/static/problems/the-bottom-line

t = int(input())

for i in range(t):
    a, b = [int(token) for token in input().split()]

    if a > b:
        print(f"Cassowary Craft sold {a - b} more aircraft")
    elif a < b:
        print(f"Lead Balloons Ltd sold {b - a} more aircraft")
    else:
        print("Cassowary Craft and Lead Balloons Ltd sold the same number of aircraft")
