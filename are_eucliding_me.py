# https://lmcodequestacademy.com/api/static/problems/are-eucliding-me


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def coprime(a, b):
    if gcd(a, b) == 1 == True:
        return "COPRIME"
    else:
        return "NOT COPRIME"


n = int(input())

results = []
for i in range(n):
    nums = [int(token) for token in input().split(",")]
    nums2, nums1 = sorted(nums)
    results.append(f"{nums1}-{nums2}={nums1 - nums2}")
    while nums1 - nums2 != 0:
        sub = nums1 - nums2
        nums1 = max(sub, nums2)
        nums2 = min(sub, nums2)
        results.append(f"{nums1}-{nums2}={nums1 - nums2}")

    results.append(coprime(nums1, nums2))
for result in results:
    print(result)
