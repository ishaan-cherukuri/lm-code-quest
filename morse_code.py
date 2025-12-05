#https://lmcodequestacademy.com/api/static/problems/morse-code
t = int(input())

for i in range(t):
    letter_code = {}
    code_letter = {}
    for i in range(26):
        inp = input()
        letter = inp[0]
        code = inp[2::]
        letter_code[letter] = code
        code_letter[code] = letter

    # print(letter_code)
    phrase = input().split()
    result_phrase = ""
    for word in phrase:
        s = ""
        for letter in word:
            s += letter_code[letter] + "   "

        result_phrase += s.strip() + "       "
    # print(result_phrase)

    decode_phrase = input().split("       ")
    print(decode_phrase)
    result_phrase = ""
    for word in decode_phrase:
        print(word)
        s = ""
        for code in word.split("   "):
            s += code_letter[code]
        
        result_phrase += s + " "
    
    print(result_phrase)

