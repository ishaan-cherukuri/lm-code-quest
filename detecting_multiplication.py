# https://lmcodequestacademy.com/api/static/problems/detecting-multipaction

t = int(input())

for i in range(t):
    indices = []
    total = 0
    i = 0
    temp_nums = [token for token in input().split()]
    temp_nums1 = [token for token in input().split()]

    for num, num1 in zip(temp_nums, temp_nums1):
        x = float(num)
        y = float(num1)

        if 0.6 <= x <= 0.85 and 0.6 <= y <= 0.85:
            total += 1
            indices.append(i)
        i += 1

    if total == 0:
        print("No multipaction events detected.")

    elif total == 1:
        print(f"A multipaction event was detected at time index {indices[0]}.")

    else:
        temp = [str(token) for token in indices]
        result = " ".join(temp)
        print(f"{total} multipaction events were detected at time indices: {result}.")
