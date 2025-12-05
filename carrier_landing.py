# https://lmcodequestacademy.com/api/static/problems/carrier-landing
def solve(name, a, b, c, d, e, f):
    slope = (b - d) / (a - c)
    slope2 = (b - f) / (a - e)
    if -1.6 <= slope <= -0.8 and -1.6 <= slope2 <= -0.8:
        return f"{name}, Clear To Land!"
    else:
        return f"{name}, Abort Landing!"


t = int(input())

for i in range(t):
    n = int(input())

    for i in range(n):
        name = input()
        a, b = [int(token) for token in input().split(",")]
        c, d = [int(token) for token in input().split(",")]
        e, f = [int(token) for token in input().split(",")]
        print(solve(name, a, b, c, d, e, f))
