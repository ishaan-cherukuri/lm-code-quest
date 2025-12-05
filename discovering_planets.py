#https://lmcodequestacademy.com/api/static/problems/discovering-planets

def solve(planet):
    temp = float(planet[0])
    water = planet[1]
    field = planet[2]
    orbit = float(planet[3])
    if temp > 100:
        return "The planet is too hot."
    
    elif temp < 0:
        return "The planet is too cold."
    
    elif water == "false":
        return "The planet has no water."
    
    elif field == "false":
        return "The planet has no magnetic field."
    
    elif orbit > 0.6:
        return "The planet's orbit is not ideal."
    
    else:
        return "The planet is habitable."
    
n = int(input())

results = []
for i in range(n):
    planets = [token for token in input().split()]
    result = solve(planets)
    results.append(result)
    
for result in results:
    print(result)