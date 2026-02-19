#Part1
with open("Day01-instruction.txt", "r") as f:
    instruction = f.read().strip()

floor = 0
for ins in instruction:
    if ins == '(':
        floor = floor + 1
    elif ins == ')':
        floor = floor - 1
print(floor)

#Part2
floor = 0
base = 0
for ins in instruction:
    base = base + 1

    if ins == '(':
        floor = floor + 1
    elif ins == ')':
        floor = floor - 1
    if floor == -1:
        print(base)
        break  #I stuck in here for quite a long time because of the indentation of 'print'and'break,also I forgot to add 'break' in the first time, so I asked copilot why my code is not working(?)

# I believe if I only type 'instruction' once and put it in the first line can make the code more brief and beautiful.
#but I'm not sure whether this choice will distroy(?) my code LOL, so I just leave it there:(