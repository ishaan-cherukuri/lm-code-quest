# https://lmcodequestacademy.com/api/static/problems/autocorrect


def haming_distance(word, mis):
    count = 0
    for i in range(len(word)):
        if word[i] != mis[i]:
            count += 1

    return count


n = int(input())
result = []

for i in range(n):
    words = {}
    d, w = [int(token) for token in input().split()]

    for j in range(d):
        word = input()
        l = len(word)

        if l in words:
            words[l].append(word)

        else:
            words[l] = [word]

    for i in range(w):
        answer = 0
        mis_word = input()
        min_distance = 10000000000

        for word in words[len(mis_word)]:
            distance = haming_distance(word, mis_word)
            if distance < min_distance:
                answer = word
                min_distance = distance

        result.append(answer)


for res in result:
    print(res)
