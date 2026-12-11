with open("day11input.txt") as file:
    lines = file.read().splitlines()

acc = 2026
for line in lines:
    words = line.split(" ")
    print(words)
    if 'if' in words:
        #conditional statement
        ifNum = int(words[-1])
        if '>' in words:
            if words[3] == '+':
                num = int(words[4])
                if acc > ifNum:
                    acc += num
            else:
                num = int(words[2])
                if acc > ifNum:
                    acc = num - acc
        else:
            if words[3] == '+':
                num = int(words[4])
                if acc < ifNum:
                    acc += num
            else:
                num = int(words[2])
                if acc < ifNum:
                    acc = num - acc

    else:
        if words[3] == '+':
            acc += int(words[4])
        else:
            acc = int(words[2]) - acc

print(acc)