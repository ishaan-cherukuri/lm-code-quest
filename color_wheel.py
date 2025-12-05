# https://lmcodequestacademy.com/api/static/problems/color-wheel


def colors(s):
    if s == "yellow":
        return "No colors need to be mixed to make yellow."
    if s == "red":
        return "No colors need to be mixed to make red."
    if s == "blue":
        return "No colors need to be mixed to make blue."
    if s == "violet":
        return "In order to make violet, blue and red must be mixed."
    if s == "red-violet":
        return "In order to make red-violet, blue and red must be mixed."
    if s == "blue-violet":
        return "In order to make blue-violet, blue and red must be mixed."
    if s == "blue-green":
        return "In order to make blue-green, blue and yellow must be mixed."
    if s == "yellow-green":
        return "In order to make yellow-green, blue and yellow must be mixed."
    if s == "green":
        return "In order to make green, blue and yellow must be mixed."
    if s == "yellow-orange":
        return "In order to make yellow-orange, red and yellow must be mixed."
    if s == "red-orange":
        return "In order to make red-orange, red and yellow must be mixed."
    if s == "orange":
        return "In order to make orange, red and yellow must be mixed."


n = int(input())

for result in [colors(input()) for i in range(n)]:
    print(result)
