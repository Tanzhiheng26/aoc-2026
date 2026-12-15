from collections import deque

directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def read_input(file):
    grids = []
    
    with open(file, "r") as f:
        grid = []    
        for line in f:
            if line == '\n':
                grids.append(grid)
                grid = []
                continue
            row = list(line.strip())
            grid.append(row)
          
    return grids

def part1(input_file):
    grids = read_input(input_file)
    ans = 1
    
    for grid in grids:
        num_cols = len(grid[0])
        robots = []
        for c in range(1, num_cols - 1):
            if grid[1][c] == '@':
                robots.append((1, c))

        num_instructions = 0
        for robot in robots:
            queue = deque([robot])
            visited = set([robot])
            steps = 0
            while queue:
                for _ in range(len(queue)):
                    r, c = queue.popleft()
                    for dr, dc in directions:
                        new_r = r + dr
                        new_c = c + dc
                        if grid[new_r][new_c] == 'S':
                            num_instructions += (steps + 1)
                        if grid[new_r][new_c] == '.' and (new_r, new_c) not in visited:
                            queue.append((new_r, new_c))
                            visited.add((new_r, new_c))
                steps += 1

        ans *= num_instructions
    
    return ans

print(part1("input.txt"))