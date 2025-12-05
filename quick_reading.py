# https://lmcodequestacademy.com/api/static/problems/quick-reading

n = int(input())


def is_legiable(mis, word):
    for letter in mis:
        if letter not in word:
            return mis

    if mis[0] == word[0] and mis[-1] == word[-1]:
        return word

    else:
        return mis


results = []
for i in range(n):
    mis, word = [token for token in input().split()]

    results.append(is_legiable(mis, word))

for result in results:
    print(result)
