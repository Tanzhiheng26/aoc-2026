def read_input(file):
    ids = []
    
    with open(file, "r") as f:    
        for line in f:
            id = int(line.strip())
            ids.append(id)
            
    return ids

def get_ans(input_file):
    ids = read_input(input_file)
    counter = {}
    part1 = 1
    part2 = 1

    for id in ids:
        counter[id] = counter.get(id, 0) + 1
    sorted_ids = [id for id, count in sorted(counter.items(), key=lambda x: x[1])]

    for i in range(-1, -4, -1):
        part1 *= sorted_ids[i]
    
    for i in range(3):
        part2 *= sorted_ids[i]

    return part1, part2

print(get_ans("input.txt"))