# https://lmcodequestacademy.com/api/static/problems/aerospace-intruders

t = int(input())

for i in range(t):
    ships = []
    n = int(input())

    for i in range(n):
        s = input().split(":")
        l = s[0].split("_")
        x, y = s[1].split(",")

        # Check if really float later
        x = int(x)
        y = int(y)

        ships.append({"name": l[0], "class": l[1], "x": x, "y": y})

    for i in range(n):
        ships.sort(key=lambda x: (x["x"], -x["y"]))
        res = ships[0]

        print(f'Destroyed Ship: {res["name"]} xLoc: {res["x"]}')

        del ships[0]

        for i in range(len(ships)):
            if ships[i]["class"] == "A":
                ships[i]["x"] -= 10
            elif ships[i]["class"] == "B":
                ships[i]["x"] -= 20
            else:
                ships[i]["x"] -= 30
