# https://lmcodequestacademy.com/api/static/problems/count-your-abcs

n = int(input())

for i in range(n):
    nums = [token for token in input().replace(" ", "")]
    print(max([nums.count(num) for num in nums]))
