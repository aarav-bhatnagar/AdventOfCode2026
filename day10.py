from collections import deque
#I am thinking BFS shortest algorithm. Therefore we can count shortest number
#of steps. We just BFS from every robot starting position

#Parse input file for regions
with open("day10input.txt") as file:
    lines = file.read().splitlines()

    regions = [[]]
    for line in lines:
        if line == '':
            regions.append([])
        else:
            regions[-1].append(line)

def BFS(region, coord):
    #Where coord is the co-ordinate of the given robot we are finding path to
    #shelter for
    queue = deque([(coord, 0)])
    visited = set()
    dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    while queue:
        current, steps = queue.popleft()
        (x, y) = current

        if region[y][x] == 'S':
            return steps

        if current in visited:
            continue

        visited.add(current)

        for dir in dirs:
            (dx, dy) = dir
            x2 = x + dx
            y2 = y + dy

            if x2 < 0 or x2 >= len(region[0]) or y2 < 0 or y2 >= len(region):
                continue

            if region[y2][x2] == '#':
                continue

            queue.append(((x2, y2), steps + 1))
    
mul = 1
for region in regions:
    allRobotSteps = 0
    for y in range(len(region)):
        for x in range(len(region[0])):
            if region[y][x] == '@':
                #We have found a robot
                steps = BFS(region, (x, y))
                allRobotSteps += steps
    mul *= allRobotSteps

print(mul)