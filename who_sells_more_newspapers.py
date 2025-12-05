# https://lmcodequestacademy.com/api/static/problems/who-sells-more-newspapers

n = int(input())

for i in range(n):
    t, h = [int(token) for token in input().split()]

    if t - h > 0:
        print(f"Times has {t - h} more subscribers")

    elif t - h < 0:
        print(f"Herald has {h - t} more subscribers")

    else:
        print(f"Times and Herald have the same number of subscribers")
