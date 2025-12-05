# https://lmcodequestacademy.com/api/static/problems/fibonacci
from functools import cache


@cache
def fib(n):
    if n == 1:
        return 0
    elif n == 2:
        return 1

    else:
        return fib(n - 1) + fib(n - 2)


t = int(input())
for i in range(t):
    n = int(input())
    print(f"{n} = {fib(n)}")
