# https://lmcodequestacademy.com/api/static/problems/past-is-prologue

t = int(input())

results = []
for i in range(t):
    n = int(input())
    records = []
    for j in range(n):
        person = {}
        s = input().split(",")
        person["session"] = s[2]
        person["event_id"] = s[3]
        person["team"] = s[-1]

        records.append(person)

    event_ids = {record["event_id"] for record in records}

    for event_id in sorted(event_ids):     
        night_count = 0
        day_count = 0
        for record in records:
            if record["event_id"] == event_id:
                if record["session"] == "Day" and record["team"] == "true":
                    day_count += 1

                elif record["session"] == "Night" and record["team"] == "true":
                    night_count += 1

        results.append(f"{event_id},{day_count},{night_count}")

for result in results:
    print(result)
