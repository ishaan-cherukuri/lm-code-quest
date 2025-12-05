# https://lmcodequestacademy.com/api/static/problems/change-for-the-world

n = int(input())

result = []

for i in range(n):
    results = {"Quarters": 0, "Dimes": 0, "Nickels": 0, "Pennies": 0}
    s = input()
    result.append(s)

    doller, cent = [token for token in s.split(".")]

    cent = int(cent)
    doller = int(doller[1::])
    amount = (doller * 100) + cent

    q = amount // 25
    results["Quarters"] += q
    amount -= 25 * q

    d = amount // 10
    results["Dimes"] += d
    amount -= 10 * d

    n = amount // 5
    results["Nickels"] += n
    amount -= 5 * n

    p = amount // 1
    results["Pennies"] += p

    for k, v in results.items():
        result.append(f"{k}={v}")

for res in result:
    print(res)
