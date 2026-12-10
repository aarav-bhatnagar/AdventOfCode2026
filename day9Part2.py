with open("day9input.txt") as file:
    lines = file.read().splitlines()
    Grid = list(map(list, lines))

connections = {
    '|': [(0, 1), (0, -1)],
    '-': [(1, 0), (-1, 0)],
    'F': [(0, 1), (1, 0)],
    '7': [(0, 1), (-1, 0)],
    'L': [(1, 0), (0, -1)],
    'J': [(0, -1), (-1, 0)],
}

dirs_to_trace = {
    ((0, 1), (0, -1)): '|',
    ((1, 0), (-1, 0)): '-',
    ((0, 1), (1, 0)): 'F',
    ((0, 1), (-1, 0)): '7',
    ((1, 0), (0, -1)): 'L',
    ((0, -1), (-1, 0)): 'J',
}

dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
H = len(Grid)
W = len(Grid[0])
total_traces = sum(cell != '#' for row in Grid for cell in row)


def is_consistent(grid):
    """Checks trace compatibility and even-crossing parity across completed rows/columns."""
    for y in range(H):
        has_dot = False
        down_crossings = 0
        for x in range(W):
            cell = grid[y][x]
            if cell == '.':
                has_dot = True
            elif cell in connections:
                if cell in ('|', 'F', '7'):
                    down_crossings += 1
                for dx, dy in connections[cell]:
                    nx, ny = x + dx, y + dy
                    if nx < 0 or nx >= W or ny < 0 or ny >= H:
                        return False
                    neighbor = grid[ny][nx]
                    if neighbor == '#':
                        return False
                    if neighbor in connections and (-dx, -dy) not in connections[neighbor]:
                        return False
        # Any horizontal cut across a single closed loop MUST have an even number of vertical crossings
        if not has_dot and down_crossings % 2 != 0:
            return False

    # Same parity check for vertical cuts between columns
    for x in range(W):
        has_dot = False
        right_crossings = 0
        for y in range(H):
            cell = grid[y][x]
            if cell == '.':
                has_dot = True
            elif cell in ('-', 'F', 'L'):
                right_crossings += 1
        if not has_dot and right_crossings % 2 != 0:
            return False

    return True


def get_valid_options(grid, x, y):
    """Returns (possible_dirs, must_connect_dirs) for a '.' tile, or None if invalid."""
    possible = []
    must_connect = []

    for dir in dirs:
        dx, dy = dir
        x2, y2 = x + dx, y + dy

        if x2 < 0 or x2 >= W or y2 < 0 or y2 >= H:
            continue

        neighbor = grid[y2][x2]
        if neighbor == '#':
            continue

        if neighbor in connections:
            if (-dx, -dy) in connections[neighbor]:
                possible.append(dir)
                must_connect.append(dir)
        else:
            possible.append(dir)

    if len(possible) < 2 or len(must_connect) > 2:
        return None
    if len(must_connect) == 2 and not all(d in possible for d in must_connect):
        return None

    return possible, must_connect


def has_premature_loop(grid):
    """Checks if any placed traces already form a closed loop smaller than the whole board."""
    visited = set()

    for y in range(H):
        for x in range(W):
            if grid[y][x] in connections and (x, y) not in visited:
                curr = (x, y)
                prev = None
                count = 0

                while True:
                    visited.add(curr)
                    count += 1
                    cx, cy = curr

                    next_pos = None
                    for dx, dy in connections[grid[cy][cx]]:
                        nx, ny = cx + dx, cy + dy
                        if (nx, ny) != prev:
                            next_pos = (nx, ny)
                            break

                    nx, ny = next_pos
                    if grid[ny][nx] == '.':
                        break
                    if (nx, ny) == (x, y):
                        return count < total_traces
                    prev, curr = curr, next_pos

    return False


def deduce(grid):
    """Propagates forced tiles and validates the board. Returns False on contradiction."""
    if not is_consistent(grid):
        return False

    changed = True
    while changed:
        changed = False
        for y in range(H):
            for x in range(W):
                if grid[y][x] != '.':
                    continue

                res = get_valid_options(grid, x, y)
                if res is None:
                    return False

                possible, must_connect = res

                if len(possible) == 2:
                    grid[y][x] = dirs_to_trace[tuple(possible)]
                    changed = True
                elif len(must_connect) == 2:
                    grid[y][x] = dirs_to_trace[tuple(must_connect)]
                    changed = True

    return is_consistent(grid) and not has_premature_loop(grid)


def solve(grid):
    """Fills remaining '.' tiles via frontier-guided backtracking."""
    if not deduce(grid):
        return None

    best_cell = None
    best_choices = None
    best_score = None

    for y in range(H):
        for x in range(W):
            if grid[y][x] == '.':
                res = get_valid_options(grid, x, y)
                if res is None:
                    return None
                possible, must_connect = res

                choices = [
                    trace for pair, trace in dirs_to_trace.items()
                    if all(d in possible for d in pair) and all(d in pair for d in must_connect)
                ]

                if not choices:
                    return None

                # Prioritize: (1) fewest choices, (2) already attached to an existing trace (len(must_connect) > 0)
                score = (len(choices), -len(must_connect), y, x)
                if best_score is None or score < best_score:
                    best_score = score
                    best_cell = (x, y)
                    best_choices = choices

    if best_cell is None:
        return grid

    bx, by = best_cell
    for trace in best_choices:
        grid_copy = [row[:] for row in grid]
        grid_copy[by][bx] = trace
        solved = solve(grid_copy)
        if solved is not None:
            return solved

    return None


solved_grid = solve(Grid)

base_print_times = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

actual_print_time = 0
for y in range(H):
    for x in range(W):
        if solved_grid[y][x] != '.' and solved_grid[y][x] != '#':
            position_factor = (1 + max(0, y) + max(0, (x * 1000)))
            actual_print_time += base_print_times[solved_grid[y][x]] * position_factor

print(actual_print_time)