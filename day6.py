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

    for num in nums:
        if all(dist[num] == n - 1 for dist in cornerDistances):
            print(num)
            break