# https://lmcodequestacademy.com/api/static/problems/count-to-10


def generate_combinations(n):
    combinations = []

    for i in range(2**n):
        binary_representation = format(i, "0" + str(n) + "b")
        combinations.append(binary_representation)

    return combinations


n = int(input())

for results in [generate_combinations(int(input())) for i in range(n)]:
    for result in results:
        print(result)
