def anagram_checker(words):
    a = words[0]
    b = words[1]

    if len(a) != len(b) or a == b:
        return False

    letter_counts = {}
    for letter in a:
        if letter not in letter_counts:
            letter_counts[letter] = 1
        else:
            letter_counts[letter] += 1

    for letter in b:
        if letter not in letter_counts:
            return False
        else:
            letter_counts[letter] -= 1

    for num in letter_counts.values():
        if num != 0:
            return False
    return True


n = int(input())
result = []
for i in range(n):
    words = input().split("|")
    if anagram_checker(words):
        result.append(f"{words[0]}|{words[1]} = ANAGRAM")
    else:
        result.append(f"{words[0]}|{words[1]} = NOT AN ANAGRAM")

for res in result:
    print(res)
