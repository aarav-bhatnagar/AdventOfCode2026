from collections import Counter

with open("AdventOfCode/day2input.txt", "r") as file:
    waypoints = file.readline()
    total = 0
    current = 'r'
    order = "roygbv"
    for waypoint in waypoints:
        x = order.index(current)
        y = order.index(waypoint)
        if y > x:
            total += y - x
        else:
            total += len(order) - (x-y)
        current = waypoint
    print(total)

"""
with open("AdventOfCode/day2input.txt", "r") as file:
    waypoints = file.readline()
    expected_items = ['r', 'o', 'y', 'g', 'b', 'v']
    counts = Counter({item: 0 for item in expected_items})
    counts.update(waypoints)
    print(counts)
    new_order = "rvbgyo"
    reorder = ""
    for letter in new_order:
        reorder += letter * (counts[letter])
    print(reorder)
"""