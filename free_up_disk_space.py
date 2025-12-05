# https://lmcodequestacademy.com/api/static/problems/free-up-disk-space
from datetime import datetime


def lockheed_rounding(place, num):
    place = abs(place)
    return round((num * (10**place))) / (10**place)


t = int(input())

for i in range(t):
    x, z = [float(token) for token in input().split()]
    z
    result = []

    for i in range(int(x)):
        s = input()
        date, time, day, size, name = [token for token in s.split()]
        size = int(size)

        d, m, y = [int(token) for token in date.split("/")]
        dt1 = datetime(y, m, d, 0, 0)
        dt2 = datetime(2019, 4, 27, 0, 0)

        time_diff = dt2 - dt1
        a = time_diff.days
        if day == "PM":
            a -= 0.5
        num = a * (size * 0.001)
        result.append({"score": num, "name": name, "val": size})

    result = sorted(result, key=lambda x: x["score"])
    result = result[::-1]

    index = 0
    total = 0

    while total < (z * 0.25):
        total += result[index]["val"] / 1000000
        print(
            result[index]["name"]
            + " "
            + f"{lockheed_rounding(3, result[index]['score']):.3f}"
        )
        index += 1
