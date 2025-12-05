t = int(input())

for _ in range(t):
    y = "ADFGVX"
    old_letters = {y[i]: i for i in range(6)}

    grid = []
    for _ in range(6):
        grid.append(list(input()))

    keyword = input()
    message = input()

    new_letters = {keyword[i]: i for i in range(len(keyword))}
    key_len = len(keyword)
    sorted_key = sorted(keyword)
    new_index = [new_letters[letter] for letter in sorted_key]
    key_dict = {keyword[i]: i for i in range(len(keyword))}
    # Old Grid
    new_grid = []
    for i in range(0, len(message) - key_len, key_len):
        new_grid.append([token for token in message[i : i + key_len]])

    remainder = message[-1 * (len(message) % key_len) : :]
    new = [""] * key_len

    print(remainder)
    # R
    s = keyword[: len(remainder)]
    for token in remainder:
        for i in range(key_len):
            if keyword[new_index[i]] in s:
                new[i] = token
    print(new)

    new_grid.append(new)

    total = ""
    for letter in new:
        total += letter
    print(total)

    transposed = [0] * key_len
    for i, j in zip(list(range(key_len)), new_index):
        transposed[j] = [row[i] for row in new_grid]

    cipher = ""
    for j in range(len(transposed[0])):
        for i in range(key_len):
            cipher += transposed[i][j]

    indices = []
    res = ""
    for i in range(0, len(cipher) - 2, 2):
        a, b = cipher[i : i + 2]
        a, b = old_letters[a], old_letters[b]
        res += grid[a][b]
        # print(a, b)
    print(res)
