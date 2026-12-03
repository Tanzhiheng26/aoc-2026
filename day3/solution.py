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
    squares = 0

    for r in range(num_rows):
        for c in range(num_cols):
            if grid[r][c] == '#':
                for i in range(min(num_rows - r - 1, num_cols - c- 1)):
                    top_right = grid[r][c + i + 1] == '#'
                    bottom_left = grid[r + i + 1][c] == '#'
                    bottom_right = grid[r + i + 1][c + i + 1] == '#'
                    if top_right and bottom_left and bottom_right:
                        squares += 1

    return squares

def part2(input_file):
    grid = read_input(input_file)
    num_rows = len(grid)
    num_cols = len(grid[0])
    squares = 0

    for r in range(num_rows):
        for c in range(num_cols):
                num_squares = min(num_rows - r - 1, num_cols - c - 1)
                for i in range(num_squares): # For each square with top left corner at (r , c)
                    num_rotations = i + 1
                    for j in range(num_rotations): # For each possible rotation of the square
                        top_left = grid[r][c + j] == '#'
                        top_right = grid[r + j][c + i + 1] == '#'
                        bottom_right = grid[r + i + 1][c + i + 1 - j] == '#'
                        bottom_left = grid[r + i + 1 - j][c] == '#'
                        if top_left and top_right and bottom_left and bottom_right:
                            squares += 1

    return squares

# print(part1("input.txt"))
# print(part2("input.txt"))