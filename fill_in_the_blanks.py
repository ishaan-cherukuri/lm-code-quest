t = int(input())

for _ in range(t):
    a, b = [int(x) for x in input().split()]

    person = {}
    for _ in range(a):
        x, y = input().split(":")
        person[x] = y.strip()

    phrases = []
    for _ in range(b):
        phrases.append(input())

    for i in range(b):
        phrase = phrases[i]
        for k, v in person.items():
            if f"[{k}]" in phrase:
                phrase = phrase.replace(f"[{k}]", v, -1)

        print(phrase)
