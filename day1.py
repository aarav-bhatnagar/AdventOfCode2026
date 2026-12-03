from collections import Counter

"""
with open("AdventOfCode/day1input.txt", "r") as file:
    nums = [int(line.strip()) for line in file if line.strip()]
    count = Counter(nums)
    top3 = count.most_common()[:3]
    print(top3[0][0] * top3[1][0] * top3[2][0])
"""

with open("AdventOfCode/day1input.txt", "r") as file:
    nums = [int(line.strip()) for line in file if line.strip()]
    count = Counter(nums)
    bottom3 = count.most_common()[-3:]
    print(bottom3[0][0] * bottom3[1][0] * bottom3[2][0])