#This problem is pretty tough, so I’m breaking it down first. I figure out what syntax I might need for each step, then let AI give me some possible approaches, and then I fill in the actual code based on that framework.
#prompt: copilot, tell me what function can be used in this step, but do not generate the entire code
with open('Day06-instruction.txt', 'r') as f:
    text = f.read()
lines = text.strip().splitlines()

size = 1000
grid = []
for i in range(size):
    grid.append([0] * size)


for line in lines:  #From here, my idea was to pull out the first part of each line to figure out which action it represents, but the only thing I could think of was using startswith. The rest — like rest = line.split('turn on') and similar parts — were generated with AI’s help

    if line.startswith("turn on"):
        action = "on"
        rest = line[len("turn on ") :]
    elif line.startswith("turn off"):
        action = "off"
        rest = line[len("turn off ") :]
    else:
        action = "toggle"
        rest = line[len("toggle ") :]


    parts = rest.split(" through ")
    left = parts[0]
    right = parts[1]


    a = left.split(",")  #Honestly, without AI, I probably wouldn’t have thought about breaking down the coordinates like this :(
    b = right.split(",")
    x1 = int(a[0])
    y1 = int(a[1])
    x2 = int(b[0])
    y2 = int(b[1])

    # For the last part, I knew I could use a nested for loop to count everything, but I kept getting confused about which loop was which. So I used Copilot to help me sort out the relationship between the layers of the loops
    for x in range(x1, x2 + 1):
        for y in range(y1, y2 + 1):
            if action == "on":
                grid[x][y] = 1
            elif action == "off":
                grid[x][y] = 0
            else:
                grid[x][y] = 1 - grid[x][y]

count_on = 0
for x in range(size):
    for y in range(size):
        if grid[x][y] == 1:
            count_on = count_on + 1

print(count_on)
