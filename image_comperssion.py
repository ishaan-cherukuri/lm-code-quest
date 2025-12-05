# https://lmcodequestacademy.com/api/static/problems/image-compression

n = int(input())
results = []

for i in range(n):
    x = int(input())
    inputs = [float(input()) for j in range(x)]

    max_inputs = max(inputs)
    min_inputs = min(inputs)

    for input in inputs:
        answer = (input - min) / (max - min) * 255
        results.append("{:.0f}".format(answer))

for result in results:
    print(result)
