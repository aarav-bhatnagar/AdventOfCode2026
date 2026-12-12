import re
import heapq
from collections import deque

EXPANSIONS = 8
OPP = {'L': 'R', 'R': 'L', 'T': 'B', 'B': 'T'}
STEP = {'L': (0, -1), 'R': (0, 1), 'T': (-1, 0), 'B': (1, 0)}

with open("day12input.txt") as file:
    text = file.read()

# ---- parse: name -> (template, mundane) ----
rooms = {}
parts = re.split(r'Room "(.)":', text)
for name, body in zip(parts[1::2], parts[2::2]):
    lines = [l.strip() for l in body.splitlines() if l.strip()]
    k = len(lines[0])
    rooms[name] = (lines[:k], lines[k:2 * k])
n = len(next(iter(rooms.values()))[0])

# A "block" is summarised by {(portA, portB): shortest steps inside the block},
# where a port = (side, index of the boundary room along that side).
# Only ports that connect to at least one other port are kept.

def level0(mund):
    m = n // 2
    doors = {'L': (m, 0), 'R': (m, n - 1), 'T': (0, m), 'B': (n - 1, m)}
    res = {}
    for a, s in doors.items():
        dist = {s: 0}
        q = deque([s])
        while q:
            r, c = q.popleft()
            for dr, dc in STEP.values():
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and mund[nr][nc] == '.' and (nr, nc) not in dist:
                    dist[nr, nc] = dist[r, c] + 1
                    q.append((nr, nc))
        for b, t in doors.items():
            if b != a and t in dist:
                res[(a, 0), (b, 0)] = dist[t]
    return res

def combine(template, sub, m):
    """Build a block from an n x n grid of sub-blocks (each m rooms wide)."""
    adj = {}
    ports_of = {X: {p for p, _ in d} for X, d in sub.items()}
    for r in range(n):
        for c in range(n):
            X = template[r][c]
            for (p, q), w in sub[X].items():
                adj.setdefault((r, c, p), []).append(((r, c, q), w))
            for p in ports_of[X]:
                s, i = p
                dr, dc = STEP[s]
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (OPP[s], i) in ports_of[template[nr][nc]]:
                    adj.setdefault((r, c, p), []).append(((nr, nc, (OPP[s], i)), 1))
    outer = {}
    for (r, c, (s, i)) in adj:
        if (s == 'L' and c == 0) or (s == 'R' and c == n - 1):
            outer[r, c, (s, i)] = (s, r * m + i)
        elif (s == 'T' and r == 0) or (s == 'B' and r == n - 1):
            outer[r, c, (s, i)] = (s, c * m + i)
    res = {}
    for src, sp in outer.items():
        dist = {src: 0}
        h = [(0, src)]
        while h:
            d, u = heapq.heappop(h)
            if d > dist[u]:
                continue
            for v, w in adj.get(u, ()):
                if d + w < dist.get(v, float('inf')):
                    dist[v] = d + w
                    heapq.heappush(h, (d + w, v))
        for dst, dp in outer.items():
            if dst != src and dst in dist:
                res[sp, dp] = dist[dst]
    return res

blocks = {X: level0(mund) for X, (_, mund) in rooms.items()}
m = 1
for level in range(EXPANSIONS + 1):     # 0 expansions = 1 level of templates
    blocks = {X: combine(rooms[X][0], blocks, m) for X in rooms}
    m *= n

top = blocks['T']
print(min(d for ((a, _), (b, _)), d in top.items() if a == 'L' and b == 'R'))