#https://lmcodequestacademy.com/api/static/problems/dot-dot-dot

alphabet = {chr((ord('a') + i)): i + 1 for i in range(26)}
n = int(input())

results = []
for i in range(n):
    total = 0
    
    for letter in input():
        total += alphabet[letter]
        
    results.append(total)
    
for result in results:
    print(result)