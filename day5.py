def app(A, acc):
    if acc == '0': return A
    return acc + A

def mul(A, acc):
    return str(int(A) * int(acc))

def div(A, acc):
    return str(int(acc) // int(A))

def rep(A, B, acc):
    return acc.replace(A, B)

def octal(acc):
    return oct(int(acc))[2:]

def bksp(acc):
    if len(acc) == 1: return '0'
    return acc[:-1]

"""
import itertools
with open("day5input.txt") as file:
    #Every input to these subfunctions are strings and return strings

    instructions = list(map(lambda x: x[1:-1], file.read().strip().split(" ")))
    nums = set()
    operations = itertools.product(instructions, repeat=3)

    for opp in operations:
        acc = '0'
        for button in opp:
            if button == 'bksp':
                acc = bksp(acc)
            elif button == 'oct':
                acc = octal(acc)
            elif len(button) == 1:
                acc = app(button[0], acc)
            elif button[0] == '*':
                acc = mul(button[1:], acc)
            elif button[0] == '/':
                acc = div(button[1:], acc)
            else:
                acc = rep(button[0], button[-1], acc)
                
        nums.add(acc)

    print(sum(filter(lambda x: x < 1000, map(int, nums))))

"""

#For part 2 I am thiinking somee sort of dfs/bfs algorithm
visited = set()
stack = ['0']
while stack:
    node = stack.pop()
    if node not in visited:
        visited.add(node)
        for neighbour in [bksp(node), rep('0', '3', node), mul('6', node), app('7', node), octal(node), mul('8', node), app('1', node), rep('1', '9', node), div('2', node)]:
            if neighbour not in visited and int(neighbour) < 10000:
                stack.append(neighbour)

print(sum(map(int, visited)))