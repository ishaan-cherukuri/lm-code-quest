#https://lmcodequestacademy.com/api/static/problems/flower-power

def num_into_flower(num):
    if num == 0:
        return [["", "", ""], ["", "*", ""], ["", "", ""]]

    elif num == 1:
        return [["\\", "", ""], ["", "*", ""], ["", "", ""]]
    
    elif num == 2:
        return [["\\", "|", ""], ["", "*", ""], ["", "", ""]]
    
    elif num == 3:
        return [["\\", "|", "/"], ["", "*", ""], ["", "", ""]]
    
    elif num == 4:
        return [["\\", "|", "/"], ["", "*", "-"], ["", "", ""]]
    
    elif num == 5:
        return [["\\", "|", "/"], ["", "*", "-"], ["", "", "\\"]]

    elif num == 6:
        return [["\\", "|", "/"], ["", "*", "-"], ["", "|", "\\"]]

    elif num == 7:
        return [["\\", "|", "/"], ["", "*", "-"], ["/", "|", "\\"]]
    
    elif num == 8:
        return [["\\", "|", "/"], ["-", "*", "-"], ["/", "|", "\\"]]
    
t = int(input())

for i in range(t):

    n = int(input())

    div = n
    count = 0
    while div > 9:
        div = div / 9
        count += 1
    
    