#We can extend from part 1 to construct the whole grid as from arbitrary co-ordinates
#we know the distance to each corner.

#Pick corners (0, 0), (0, n-1), (n-1, 0), (n-1, n-1)

import math
from collections import deque

def sep(s):
    #7-8
    #6-9,8
    fromLight, toLight = s.split('-')
    toLightList = toLight.split(',')
    return (int(fromLight), list(map(int, toLightList)))

def bfs(start, adj):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        curr = queue.popleft()
        for neighbor in adj[curr]:
            if neighbor not in distances:
                distances[neighbor] = distances[curr] + 1
                queue.append(neighbor)

    return distances

def rotate90(grid):
    #Rotate 90 degrees clockwise
    return [list(row) for row in zip(*grid[::-1])]

def flipHorizontal(grid):
    return [row[::-1] for row in grid]

def findInGrid(grid, target):
    for y in range(len(grid)):
        for x in range(len(grid)):
            if grid[y][x] == target:
                return (x, y)

with open("day6input.txt", "r") as file:
    lines = file.read().splitlines()
    """
    The one in the exact middle is the light where you can reach every corner
    in exactly n - 1 steps where n is the size of the grid

    You can tell you have reached a corner when the piece only connects to
    2 other pieces

    BFS

    Therefore if we switch this and do BFS on each corner is more efficient
    """

    #Parse input
    instructions = list(map(sep, lines))

    nums = set()
    for x in instructions:
        nums.add(x[0])
        for y in x[1]:
            nums.add(y)

    n = int(math.sqrt(len(nums)))

    #Build undirected adjacency map
    adj = {num: set() for num in nums}
    for fromLight, toLightList in instructions:
        for toLight in toLightList:
            adj[fromLight].add(toLight)
            adj[toLight].add(fromLight)

    #Find the 4 corners (only connected to 2 other pieces)
    corners = [num for num in nums if len(adj[num]) == 2]

    #Therefore given (n = 41), the centre will reach all corners in 40 steps
    #We only need to BFS from the 4 corners instead of all starting points
    cornerDistances = [bfs(c, adj) for c in corners]

    #Pair each corner's distance map with its actual grid coordinate
    d0 = cornerDistances[0]
    adjacent = [cornerDistances[i] for i in range(1, 4) if d0[corners[i]] == n - 1]
    opposite = [cornerDistances[i] for i in range(1, 4) if d0[corners[i]] == 2 * (n - 1)][0]

    orderedCorners = [
        ((0, 0), d0),
        ((0, n - 1), adjacent[0]),
        ((n - 1, 0), adjacent[1]),
        ((n - 1, n - 1), opposite),
    ]

    Grid = [[0 for _ in range(n)] for _ in range(n)]

    for y in range(n):
        for x in range(n):
            for num in nums:
                if all(
                    abs(cx - x) + abs(cy - y) == dist[num]
                    for (cx, cy), dist in orderedCorners
                ):
                    Grid[y][x] = num
                    break

    #Generate all 8 possible orientations (4 rotations x 2 flips)
    orientations = []
    currGrid = Grid
    for _ in range(4):
        orientations.append(currGrid)
        orientations.append(flipHorizontal(currGrid))
        currGrid = rotate90(currGrid)

    #Target coordinates from the prompt
    target1 = (47, 30)
    target2 = (29, 59)
    target3 = (56, 35)

    for orientedGrid in orientations:
        x1, y1 = findInGrid(orientedGrid, 1)
        x2, y2 = findInGrid(orientedGrid, 2)
        x3, y3 = findInGrid(orientedGrid, 3)

        #Offset needed to put light 1 at target1
        dx = target1[0] - x1
        dy = target1[1] - y1

        #Check if the same offset aligns lights 2 and 3
        if (x2 + dx, y2 + dy) == target2 and (x3 + dx, y3 + dy) == target3:
            x2026, y2026 = findInGrid(orientedGrid, 2026)
            print(f"{x2026 + dx},{y2026 + dy}")
            break