# https://lmcodequestacademy.com/api/static/problems/chinese-zodiac


def round_num(num):
    rep = str(num)
    power = len(rep) - 2
    if str(int(((10**power) * num)))[-1] == "5":
        return int(rep.split(".")[0])
    else:
        return round(num)


n = int(input())
results = []

elemnts = ["Wood", "Fire", "Earth", "Metal", "Water"]
animals = [
    "Rat",
    "Ox",
    "Tiger",
    "Rabbit",
    "Dragon",
    "Snake",
    "Horse",
    "Goat",
    "Monkey",
    "Rooster",
    "Dog",
    "Pig",
]
for i in range(n):
    result = []
    year = int(input())

    result.append(str(year))

    if year % 2 == 0:
        result.append("Yang")
    else:
        result.append("Yin")

    result.append(elemnts[round_num(((year - 4) % 10) / 2)])
    result.append(animals[(year - 4) % 12])
    results.append(" ".join(result))

for res in results:
    print(res)
