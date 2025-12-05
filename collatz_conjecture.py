# https://lmcodequestacademy.com/problem/are-eucliding-me

n = int(input())

results = []
for i in range(n):
    total = 1
    num = int(input())
    og_num = num
    while num != 1:
        total += 1
        if num % 2 == 0:
            num = num / 2
        else:
            num = (num * 3) + 1
    results.append(f"{og_num}:{total}")

for result in results:
    print(result)
