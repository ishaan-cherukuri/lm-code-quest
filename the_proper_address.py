def ip_checker(s: str) -> bool:
    tokens = [int(i) for i in s.split(".")]
    if max(tokens) <= 255:
        return True
    else:
        return False


n = int(input())

for i in range(n):
    input_ = input()
    length = len(input_.split("."))
    if ip_checker(input_) == True and length == 4:
        print("VALID")
    else:
        print("INVALID")
