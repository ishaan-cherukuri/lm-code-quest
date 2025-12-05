n = int(input())

results = []
for i in range(n):
    hours = 0
    minutes = 0

    s = input()
    times = [token for token in s.split(",")]
    name = times[0]

    for time in times[1::]:
        hour, minute = [int(token) for token in time.split(":")]
        hours += hour
        minutes += minute

    hours += minutes // 60
    minutes = minutes % 60

    if hours == 1:
        hours_text = "1 hour"

    elif hours > 1:
        hours_text = f"{hours} hours"

    if minutes == 1:
        minutes_text = "1 minute"x

    elif minutes > 1:
        minutes_text = f"{minutes} minutes"

    elif minutes == 0:
        minutes_text = ""

    results.append(f"{name}={hours_text} {minutes_text}")

for result in results:
    print(result)
