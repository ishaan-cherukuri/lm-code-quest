# https://lmcodequestacademy.com/api/static/problems/trust-but-verify

t = int(input())
a = 792250721
b = 683117105
c = 1215387974
d = 1767829900
for i in range(t):
    s = input()
    master = "".join([str(bin(ord(token)))[2::] for token in s])
    len_master = len(master)

    while not (len_master % 128 == 0):
        master += "1"
        len_master += 1
    print(len_master)
    for i in range(0, len_master, 32):
        print
        print(master[i : i + 32])
