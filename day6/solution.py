from collections import defaultdict

def read_input(file):
    adj_list = defaultdict(list)
    
    with open(file, "r") as f:    
        for line in f:
            u, v_list = line.strip().split('-')
            v_list = v_list.split(',')
            for v in v_list:
                adj_list[u].append(v)
                adj_list[v].append(u)
        
    return adj_list

def part1(input_file):
    adj_list = read_input(input_file)
    corners = []
    edges = set()
    inner_lights = []
    
    for u, v_list in adj_list.items():
        if len(v_list) == 2:
            corners.append(u)
        elif len(v_list) == 3:
            edges.add(u)
        else:
            inner_lights.append(u)

    length = int(len(adj_list)**0.5)
    grid = [['0'] * length for _ in range(length)]
    grid[0][0] = corners[0] # start with any corner

    # Top left to top right
    grid[0][1] = adj_list[grid[0][0]][0]
    for c in range(2, length):
        for v in adj_list[grid[0][c - 1]]:
            if (v in edges or v in corners) and v != grid[0][c - 2]:
                grid[0][c] = v

    # Top left to bottom left
    grid[1][0] = adj_list[grid[0][0]][1]
    for r in range(2, length):
        for v in adj_list[grid[r - 1][0]]:
            if (v in edges or v in corners) and v != grid[r - 2][0]:
                grid[r][0] = v

    # Bottom left to bottom right
    for v in adj_list[grid[length - 1][0]]:
        if v != grid[length - 2][0]:
            grid[length - 1][1] = v
    for c in range(2, length):
        for v in adj_list[grid[length - 1][c - 1]]:
            if (v in edges or v in corners) and v != grid[length - 1][c - 2]:
                grid[length - 1][c] = v

    # Top right to bottom right
    for v in adj_list[grid[0][length - 1]]:
            if v != grid[0][length - 2]:
                grid[1][length - 1] = v
    for r in range(2, length):
        for v in adj_list[grid[r - 1][length - 1]]:
            if (v in edges or v in corners) and v != grid[r - 2][length - 1]:
                grid[r][length - 1] = v

    for r in range(1, length - 1):
        for c in range(1, length - 1):
            for v in set(adj_list[grid[r - 1][c]]) & set(adj_list[grid[r][c - 1]]):
                if v != grid[r - 1][c - 1]:
                    grid[r][c] = v

    return grid[length // 2][length // 2]

print(part1("input.txt"))