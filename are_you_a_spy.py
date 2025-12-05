#https://lmcodequestacademy.com/api/static/problems/are-you-a-spy

def check(ch):
    if (ch >= 'A' and ch <= 'Z'):
        return True
    elif (ch >= 'a' and ch <= 'z'):
        return True
    else:
        return False

n = int(input())

result = []

for i in range(n):
    is_code = True

    s = input().split("|")
    s[0].replace(" ", "")
    s[1].replace(" ", "")
    s1 = s[0].lower()
    s2 = s[1].lower()

    letter_count1 = {letter for letter in s1 if check(letter)}
    letter_count2 = {letter for letter in s2 if check(letter)}
    
    for letter in letter_count2:
        if letter not in letter_count1:
            is_code = False
            break

    if is_code == False:
        result.append("You're not a secret agent!")
        
    else:
        result.append("That's my secret contact!")

for res in result:
    print(res)