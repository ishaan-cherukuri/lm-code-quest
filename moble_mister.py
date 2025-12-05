# https://lmcodequestacademy.com/api/static/problems/mobile-miser

n = int(input())

results = []
for i in range(n):
    s = input()
    num = float(s[1::])

    one = "{:.2f}".format(num * 0.15)
    two = "{:.2f}".format(num * 0.18)
    three = "{:.2f}".format(num * 0.2)

    results.append(f"Total of the bill: {s}")
    results.append(f"15% = ${one}")
    results.append(f"18% = ${two}")
    results.append(f"20% = ${three}")

for result in results:
    print(result)
