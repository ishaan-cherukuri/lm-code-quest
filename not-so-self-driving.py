#https://lmcodequestacademy.com/api/static/problems/not-so-self-driving

n = int(input())
for i in range(n):
    speed, obstacle = [float(token) for token in input().split(":")]
    if speed >= obstacle:
        print("SWERVE")
    elif speed * 5 >= obstacle:
        print("BRAKE")
    else:
        print("SAFE")