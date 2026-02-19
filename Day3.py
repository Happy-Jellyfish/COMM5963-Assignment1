with open("Day03-instruction.txt", "r") as f:
    instruction = f.read().strip()
#Part1
visited = set()
x = 0
y = 0
visited.add((x, y))

for ch in instruction:
    if ch == '^':
        y = y + 1
    elif ch == 'v':
        y = y - 1
    elif ch == '>':
        x = x + 1
    elif ch == '<':
        x = x - 1
    visited.add((x, y)) #I always forget to add the (0,0),when I get the wrong answer,I use copilot to add these lines.
print(len(visited))

#Part2
x1=0
y1=0
x2=0
y2=0
visited2 = set()
visited2.add((0, 0))

step = 0
for i in instruction:
    step = step + 1
    if step % 2 == 1:
        if i == '^':
            y1 = y1 + 1
        elif i == 'v':
            y1 = y1 - 1
        elif i == '>':
            x1 = x1 + 1
        elif i == '<':
            x1 = x1 - 1
        visited2.add((x1, y1))  #thank you copilot :(
    else:
        if i == '^':
            y2 = y2 + 1
        elif i == 'v':
            y2 = y2 - 1
        elif i == '>':
            x2 = x2 + 1
        elif i == '<':
            x2 = x2 - 1
        visited2.add((x2, y2)) #thank you again copilot :(
print(len(visited2))

