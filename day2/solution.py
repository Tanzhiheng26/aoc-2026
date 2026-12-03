waypoints  = ['r', 'o', 'y', 'g', 'b', 'v']
index = { waypoints[i]: i for i in range(len(waypoints)) } 

def read_input(file):
    with open(file, "r") as f:    
        return f.read().strip()

def part1(input_file):
    instructions = read_input(input_file)
    total_distance = 0
    x = 0

    # x + y ≡ z (mod m), where x is the current position, y is the distance travelled and z is the next position
    # y ≡ z - x (mod m)
    for instruction in instructions:
        z = index[instruction]
        y = (z - x) % len(waypoints) if z != x else len(waypoints) # robot cannot stay at the same position
        total_distance += y
        x = z

    return total_distance

def part2(input_file):
    instructions = read_input(input_file)
    total_distance = 0
    counter = {}

    for instruction in instructions:
        counter[instruction] = counter.get(instruction, 0) + 1

    # r -> v -> b -> g -> y -> o
    curr_index = 0
    for i in range(0, -len(waypoints), -1):
        count = counter.get(waypoints[i], 0)
        if count == 0:
            continue

        next_index = index[waypoints[i]]
        distance = (next_index - curr_index) % len(waypoints) if next_index != curr_index else len(waypoints)
        total_distance += distance + len(waypoints) * (count - 1)
        curr_index = next_index

    return total_distance

print(part1("input.txt"))
print(part2("input.txt"))