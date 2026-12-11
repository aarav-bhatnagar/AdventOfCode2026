import math
with open("day11input.txt") as file:
    lines = file.read().splitlines()
    
instructions = []
for line in lines:
    words = line.split(" ")
    op = words[3]
    val = int(words[4]) if op == '+' else int(words[2])
    cond_op = words[7] if 'if' in words else None
    cond_val = int(words[8]) if 'if' in words else None
    instructions.append((op, val, cond_op, cond_val))

def merge_intervals(intervals):
    if not intervals:
        return []
    # Sort by start, then end
    intervals.sort()
    merged = [intervals[0]]
    for lo, hi in intervals[1:]:
        prev_lo, prev_hi = merged[-1]
        # Merge if overlapping or directly adjacent (e.g., [1, 3] and [4, 6])
        if lo <= prev_hi + 1:
            merged[-1] = (prev_lo, max(prev_hi, hi))
        else:
            merged.append((lo, hi))
    return merged

# Start with the single exact point [2026, 2026]
intervals = [(2026, 2026)]

for op, val, cond_op, cond_val in reversed(instructions):
    next_intervals = []
    
    for lo, hi in intervals:
        # Reverse the math on the entire interval [lo, hi]
        if op == '+':
            cand_lo, cand_hi = lo - val, hi - val
        else:
            cand_lo, cand_hi = val - hi, val - lo

        if cond_op is None:
            next_intervals.append((cand_lo, cand_hi))
        elif cond_op == '>':
            # Branch 1 (Executed): candidate > cond_val  => [cond_val + 1, inf)
            exec_lo = max(cand_lo, cond_val + 1)
            if exec_lo <= cand_hi:
                next_intervals.append((exec_lo, cand_hi))
                
            # Branch 2 (Skipped): curr <= cond_val => (-inf, cond_val]
            skip_hi = min(hi, cond_val)
            if lo <= skip_hi:
                next_intervals.append((lo, skip_hi))
        elif cond_op == '<':
            # Branch 1 (Executed): candidate < cond_val => (-inf, cond_val - 1]
            exec_hi = min(cand_hi, cond_val - 1)
            if cand_lo <= exec_hi:
                next_intervals.append((cand_lo, exec_hi))
                
            # Branch 2 (Skipped): curr >= cond_val => [cond_val, inf)
            skip_lo = max(lo, cond_val)
            if skip_lo <= hi:
                next_intervals.append((skip_lo, hi))

    intervals = merge_intervals(next_intervals)

# Sum the sizes of all disjoint intervals
total_valid = sum(hi - lo + 1 for lo, hi in intervals)
print(total_valid)