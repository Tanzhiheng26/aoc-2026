from collections import deque

def read_input(file):
    input = []
    
    with open(file, "r") as f:    
        for line in f:
            input.append(line.strip().split(": ")[1])
            
    return input

def part1(input_file):
    seed, start, length = read_input(input_file)
    seed = list(seed)
    start = int(start)
    length = int(length)
    n = 1

    while len(seed) < start + length:
        for j in range(n - 1 + n - 1, n - 2, -1):
            seed.append(seed[j])
        n += 1

    return ''.join(seed[start - 1:start - 1 + length])

print(part1("input.txt"))