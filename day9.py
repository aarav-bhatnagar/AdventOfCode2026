with open("day9input.txt") as file:
    lines = file.read().splitlines()
    Grid = list(map(list, lines))

# Map each trace to the directions it connects to: (dx, dy)
connections = {
    '|': [(0, 1), (0, -1)],
    '-': [(1, 0), (-1, 0)],
    'F': [(0, 1), (1, 0)],
    '7': [(0, 1), (-1, 0)],
    'L': [(1, 0), (0, -1)],
    'J': [(0, -1), (-1, 0)],
}

# Keys match the exact order of `dirs` below, so no sorting is needed
dirs_to_trace = {
    ((0, 1), (0, -1)): '|',
    ((1, 0), (-1, 0)): '-',
    ((0, 1), (1, 0)): 'F',
    ((0, 1), (-1, 0)): '7',
    ((1, 0), (0, -1)): 'L',
    ((0, -1), (-1, 0)): 'J',
}

dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

# Repeat passes until no more damaged traces can be deduced
changed = True
while changed:
    changed = False
    for y in range(len(Grid)):
        for x in range(len(Grid[0])):
            if Grid[y][x] != '.':
                continue

            possible = []
            must_connect = []

            for dir in dirs:
                (dx, dy) = dir
                x2 = x + dx
                y2 = y + dy

                # Out of bounds -> blocked
                if x2 < 0 or x2 >= len(Grid[0]) or y2 < 0 or y2 >= len(Grid):
                    continue

                neighbor = Grid[y2][x2]

                # Obstruction -> blocked
                if neighbor == '#':
                    continue

                # Neighbor is a known trace
                if neighbor in connections:
                    # Check if the neighbor connects back to (x, y)
                    if (-dx, -dy) in connections[neighbor]:
                        possible.append(dir)
                        must_connect.append(dir)
                    # Otherwise, it doesn't point at us -> blocked
                else:
                    # Neighbor is '.' -> still potentially connectable
                    possible.append(dir)

            # Case 1: 2 directions are blocked, leaving only 2 possible directions
            if len(possible) == 2:
                Grid[y][x] = dirs_to_trace[tuple(possible)]
                changed = True
            # Case 2: 2 neighbors are already confirmed traces pointing into this tile
            elif len(must_connect) == 2:
                Grid[y][x] = dirs_to_trace[tuple(must_connect)]
                changed = True

base_print_times = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

actual_print_time = 0
for y in range(len(Grid)):
    for x in range(len(Grid[0])):
        if Grid[y][x] != '.' and Grid[y][x] != '#':
            position_factor = (1 + max(0, y) + max(0, (x * 1000)))
            actual_print_time += base_print_times[Grid[y][x]] * position_factor

print(actual_print_time)