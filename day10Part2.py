from collections import deque
import heapq

with open("day10input.txt") as file:
    regions = [
        block.splitlines()
        for block in file.read().strip().split("\n\n")
        if block.strip()
    ]


def compute_shelter_distances(region, shelters):
    """Reverse BFS from all shelters to get exact single-robot distance to nearest shelter."""
    height, width = len(region), len(region[0])
    dist = [[float("inf")] * width for _ in range(height)]
    q = deque()

    for sx, sy in shelters:
        dist[sy][sx] = 0
        q.append((sx, sy))

    dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    while q:
        x, y = q.popleft()
        d = dist[y][x] + 1
        for dx, dy in dirs:
            nx, ny = x + dx, y + dy
            if (
                0 <= nx < width
                and 0 <= ny < height
                and region[ny][nx] != "#"
                and dist[ny][nx] > d
            ):
                dist[ny][nx] = d
                q.append((nx, ny))

    return dist


def solve_region_astar(region):
    height, width = len(region), len(region[0])
    starts = []
    shelters = set()

    # Precompute walkable grid for fast boolean lookups
    walkable = [[False] * width for _ in range(height)]

    for y in range(height):
        for x in range(width):
            ch = region[y][x]
            if ch != "#":
                walkable[y][x] = True
                if ch == "@":
                    starts.append((x, y))
                elif ch == "S":
                    shelters.add((x, y))

    dist = compute_shelter_distances(region, shelters)

    initial_state = tuple(sorted(starts))
    h0 = max(dist[y][x] for x, y in initial_state)

    # Priority queue items: (f_score, steps, state)
    pq = [(h0, 0, initial_state)]
    best_steps = {initial_state: 0}

    dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    while pq:
        f, steps, current = heapq.heappop(pq)

        if steps > best_steps.get(current, float("inf")):
            continue

        # Heuristic is 0 if and only if every robot is on a shelter
        if f == steps:
            return steps

        next_steps = steps + 1

        for dx, dy in dirs:
            # Sort robots furthest along movement vector first
            if dx == 1:
                ordered = sorted(current, key=lambda p: p[0], reverse=True)
            elif dx == -1:
                ordered = sorted(current, key=lambda p: p[0])
            elif dy == 1:
                ordered = sorted(current, key=lambda p: p[1], reverse=True)
            else:
                ordered = sorted(current, key=lambda p: p[1])

            next_positions = set()
            max_h = 0

            for x, y in ordered:
                nx, ny = x + dx, y + dy
                if (
                    0 <= nx < width
                    and 0 <= ny < height
                    and walkable[ny][nx]
                    and (nx, ny) not in next_positions
                ):
                    pos = (nx, ny)
                else:
                    pos = (x, y)

                next_positions.add(pos)
                d = dist[pos[1]][pos[0]]
                if d > max_h:
                    max_h = d

            next_state = tuple(sorted(next_positions))

            if next_steps < best_steps.get(next_state, float("inf")):
                best_steps[next_state] = next_steps
                heapq.heappush(pq, (next_steps + max_h, next_steps, next_state))


mul = 1
for i, region in enumerate(regions, 1):
    steps = solve_region_astar(region)
    print(f"Region {i}: {steps}")
    mul *= steps

print("Total:", mul)