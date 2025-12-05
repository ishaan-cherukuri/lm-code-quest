def isPalindrome(token):
    for i in range(0, len(token) // 2):
        if token[i] != token[len(token) - i - 1]:
            return False
    return True


t = int(input())

for l in range(t):
    n = int(input())
    works = True
    res = []

    for k in range(1, n + 1):
        word = input().strip().lower()

        if not isPalindrome(word):
            works = False
            res.append(k)

    if works:
        print(True)
    else:
        print(f"False - {', '.join(map(str, res))}")
