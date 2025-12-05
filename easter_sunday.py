# https://lmcodequestacademy.com/api/static/problems/easter-sunday
def calculate_easter_date(year):
    a = year % 19
    b = year % 4
    c = year % 7
    k = year // 100
    p = (13 + 8 * k) // 25
    q = k // 4
    m = (15 - p + k - q) % 30
    n = (4 + k - q) % 7
    d = (19 * a + m) % 30
    e = (2 * b + 4 * c + 6 * d + n) % 7
    
    day = 22 + d + e
    month = 3 
    
    if day > 31:
        day -= 31
        month = 4 

    if day == 25 and month == 4 and d == 28 and e == 6 and a > 10:
        day = 18
    elif day == 26 and month == 4 and d == 29 and e == 6:
        day = 19
    
    return f"{year}/{month:02d}/{day:02d}"

t = int(input())

for i in range(t):
    print(calculate_easter_date(int(input())))