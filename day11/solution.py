def read_input(file):
    instructions = []
    
    with open(file, "r") as f:    
        for line in f:
            instruction = line.strip().split(' = ')[1]
            if 'if' in instruction:
                instruction += ' else acc'
            instructions.append(instruction)
            
    return instructions

def part1(input_file):
    instructions = read_input(input_file)
    acc = 2026
    for instruction in instructions:
        acc = eval(instruction)
    return acc

print(part1("input.txt"))