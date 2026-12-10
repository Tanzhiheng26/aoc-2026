from collections import defaultdict

def read_input(file):
    coordinates = {}
    instructions = defaultdict(list)
    
    with open(file, "r") as f:    
        for line in f:
            instruction = line.strip()
            location = instruction.split(" is")[0]
            if "at" in instruction:
                x, y = instruction.split("at ")[1].split(',')
                coordinates[location] = int(x), int(y)
            elif "from" in instruction:
                xy, l = instruction.split("is ")[1].split(" from ")
                x, y = xy.split(',')
                instructions[location].append((0, l, (int(x), int(y))))
            else:
                l1, l2 = instruction.split("between ")[1].split(" and ")
                instructions[location].append((1, l1, l2))
            
    return coordinates, instructions

def part1(input_file):
    coordinates, instructions = read_input(input_file)
    
    def dfs(location):
        if location in coordinates:
            return coordinates[location]

        for instruction in instructions[location]:
            if instruction[0] == 0:
                x, y = dfs(instruction[1])
                dx, dy = instruction[2]
                return x + dx, y + dy
            else:
                l1 = instruction[1]
                l2 = instruction[2]
                x1, y1 = dfs(l1)
                x2, y2 = dfs(l2)
                return (x1 + x2) // 2, (y1 + y2) // 2

    return dfs("SHOVEL")

print(part1("input.txt"))