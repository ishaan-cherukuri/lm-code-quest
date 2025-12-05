n = int(input())

results = []

for i in range(n):
    results_doller = {100: 0, 50: 0, 20: 0, 10: 0, 5: 0, 2: 0, 1: 0}
    results_coins = {0.25: 0, 0.1: 0, 0.05: 0, 0.01: 0}

    s = input()
    doller, cent = [float(token) for token in s.split(".")]
    cent = cent / 100

    og = doller
    of = cent

    for k in results_doller.keys():
        q = doller // k

        if q == 0:
            continue
        else:
            results_doller[k] = q
            doller -= k * q

    for k in results_coins.keys():
        q = int(str(cent / k).split(".")[0])

        if q == 0:
            continue
        else:
            results_coins[k] = q
            cent = round(cent - (k * q), 2)

    results.append(list(results_doller.values()) + list(results_coins.values()))


for nums in results:
    for num in nums:
        print(int(num), end="")
    print()
