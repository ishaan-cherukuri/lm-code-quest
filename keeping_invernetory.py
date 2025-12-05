# https://lmcodequestacademy.com/api/static/problems/keeping-inventory
import string

master = {char: index for index, char in enumerate(string.ascii_uppercase.replace("O", ""))}
master.update({"/": -3, ".": -2, "-": -1})
for i in range(10):  
    master[str(i)] = len(master)
master["O"] = master["0"]  

def get_key(word):
    return [master.get(c, float("inf")) for c in word] 
try:
    t = int(input().strip())  
except ValueError:
    print("Invalid input for number of test cases")
    exit(1)

for _ in range(t):
    try:
        x = int(input().strip())  
        words = [input().strip() for _ in range(x)]
    except (ValueError, EOFError):
        print("Invalid input format or insufficient lines")
        exit(1)

    words.sort(key=get_key)  
    print("\n".join(words))
