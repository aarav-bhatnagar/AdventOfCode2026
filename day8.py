"""
with open('day8input.txt') as file:
    lines = file.read().splitlines()
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1])
    length = int(lines[2].split()[-1])

    construct = seed
    step = 1
    while len(construct) < start + length:
        substring = construct[step-1:step+step-1]
        construct += substring[::-1]
        step += 1
    print(construct[start-1:start+length-1])
"""

#For part 2 the simple brute force approach will be too inefficient
#Because the seed starts with letters, and no new letters are introduced, the
#final password is also made from those letters, this suggests there is an
#efficient solution/algorithm/program

import math

with open('day8input.txt') as file:
    lines = file.read().splitlines()
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1]) + 100000000000000
    length = int(lines[2].split()[-1])

seed_len = len(seed)
password = []

# Trace each letter of the password independently
for target_pos in range(start, start + length):
    pos = target_pos
    
    # Jump backward until our position lands inside the original seed
    while pos > seed_len:
        # 1. How many characters after the seed is this position?
        added_offset = pos - seed_len
        
        # 2. Which Step created this position?
        step = math.ceil((-1 + math.sqrt(1 + 8 * added_offset)) / 2)
        
        # 3. Where did the previous Step end?
        prev_step_end = seed_len + (step - 1) * step // 2
        
        # 4. How far into the current Step's added chunk is our position? (0-based)
        index_in_chunk = pos - prev_step_end - 1
        
        # 5. Reverse the flip to find where it was copied from
        # Step N copied from positions [step ... 2*step - 1]
        pos = (2 * step - 1) - index_in_chunk
        
    # Convert 1-based position to 0-based string index
    password.append(seed[pos - 1])

print("".join(password))
