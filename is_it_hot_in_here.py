#https://lmcodequestacademy.com/api/static/problems/is-it-hot-in-here

n = int(input())

result = []
for i in range(n):
    t = int(input())

    for i in range(t):
        s = input()
        temp, type = [token for token in s.split()]
        temp = float(temp)

        if type == "F":
            new_temp = 5/9 * (temp - 32)
            rounded_temp = round(new_temp, 1)
            result.append(f"{s} = {rounded_temp} C")
        else:
            new_temp = ((9 * temp) + 160) / 5
            rounded_temp = round(new_temp, 1)
            result.append(f"{s} = {rounded_temp} F")

for res in result:
    print(res)
