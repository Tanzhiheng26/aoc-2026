print_times = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

def read_input(file):
    grid = []
    
    with open(file, "r") as f:    
        for line in f:
            row = list(line.strip())
            grid.append(row)
          
    return grid

def part1(input_file):
    grid = read_input(input_file)
    num_rows = len(grid)
    num_cols = len(grid[0])

    def deduce(r, c):
        if grid[r][c] == '.':
            above = below = left = right = 0
            confirmed = possible = 0
            # above
            if r - 1 >= 0 and grid[r - 1][c] in ['|', 'F', '7', '.']:
                above = 1 if grid[r - 1][c] == '.' else 2
                if above == 1:
                    possible += 1
                else:
                    confirmed += 1
            # below
            if r + 1 < num_rows and grid[r + 1][c] in ['|', 'L', 'J', '.']:
                below = 1 if grid[r + 1][c] == '.' else 2
                if below == 1:
                    possible += 1
                else:
                    confirmed += 1                
            
            # left 
            if c - 1 >= 0 and grid[r][c - 1] in ['-', 'L', 'F', '.']:
                left = 1 if grid[r][c - 1] == '.' else 2
                if left == 1:
                    possible += 1
                else:
                    confirmed += 1

            # right
            if c + 1 < num_cols and grid[r][c + 1] in ['-', '7', 'J', '.']:
                right = 1 if grid[r][c + 1] == '.' else 2
                if right == 1:
                    possible += 1
                else:
                    confirmed += 1                
            
            if confirmed == 2:
                if above == 2 and below == 2:
                    grid[r][c] = '|'
                elif above == 2 and left == 2:
                    grid[r][c] = 'J'
                elif above == 2 and right == 2:
                    grid[r][c] = 'L'
                elif below == 2 and left == 2:
                    grid[r][c] = '7'
                elif below == 2 and right == 2:
                    grid[r][c] = 'F'
                elif left == 2 and right == 2:
                    grid[r][c] = '-'
                return True
            elif confirmed + possible == 2:
                if above and below:
                    grid[r][c] = '|'
                elif above and left:
                    grid[r][c] = 'J'
                elif above and right:
                    grid[r][c] = 'L'
                elif below and left:
                    grid[r][c] = '7'
                elif below and right:
                    grid[r][c] = 'F'
                elif left and right:
                    grid[r][c] = '-'
                return True

            return False

    while True:
        updated = False
        for r in range(num_rows):
            for c in range(num_cols):
                if deduce(r, c):
                    updated = True
        if not updated:
            break

    total_time = 0
    for r in range(num_rows):
        for c in range(num_cols):
            position_factor = 1 + r + c * 1000
            total_time += print_times.get(grid[r][c], 0) * position_factor
    
    return total_time

print(part1("input.txt"))
