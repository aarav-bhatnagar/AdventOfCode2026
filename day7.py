from collections import defaultdict
with open("day7input.txt", "r") as file:
    lines = file.read().splitlines()
    #Parse to form set of rules
    #Then either work from shovel or to shovel
    #From shovel is more efficient

    #co-ordinates stored as a pair/tuple of 2 integers
    known_locations = defaultdict()
    while len(lines) > 0 and "SHOVEL" not in known_locations:
        offset = 0
        for i in range(len(lines)):
            words = lines[i - offset].split()
            if words[1] == "is" and words[2] == "at":
                x, y = map(int, words[3].split(','))
                known_locations[words[0]] = (x, y)
                lines.pop(i - offset)
                offset += 1
            elif words[1] == "is" and words[3] == "from" and words[4] in known_locations:
                Y = words[0]
                X = known_locations[words[4]]
                dx, dy = map(int, words[2].split(','))
                known_locations[Y] = (X[0] + dx, X[1] + dy)
                lines.pop(i - offset)
                offset += 1
            elif words[1] == "is" and words[2] == "between" and words[4] == "and" and words[3] in known_locations and words[5] in known_locations:
                (x1, y1) = known_locations[words[3]]
                (x2, y2) = known_locations[words[5]]
                known_locations[words[0]] = ((x1 + x2) // 2, (y1 + y2) // 2)
                lines.pop(i - offset)
                offset += 1

    print(known_locations["SHOVEL"])