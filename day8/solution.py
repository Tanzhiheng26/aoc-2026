from sympy import symbols, solve
import math

def read_input(file):
    input = []
    
    with open(file, "r") as f:    
        for line in f:
            input.append(line.strip().split(": ")[1])
            
    return input

def part1(input_file):
    seed, pw_start, pw_length = read_input(input_file)
    seed = list(seed)
    pw_start = int(pw_start)
    pw_length = int(pw_length)
    n = 1

    while len(seed) < pw_start + pw_length:
        for j in range(n - 1 + n - 1, n - 2, -1):
            seed.append(seed[j])
        n += 1

    return ''.join(seed[pw_start - 1:pw_start - 1 + pw_length])

# Hint: https://www.reddit.com/r/adventofcode/s/EHtoU7oWDB
def part2(input_file):
    seed, pw_start, pw_length = read_input(input_file)
    seed = list(seed)
    pw_start = 100000000000000 + int(pw_start)
    pw_length = int(pw_length)
    seed_length = len(seed)

    def S(n):
        if n <= seed_length:
            return seed[n - 1]

        x = symbols('x')
        equation = x**2 + x - 2*(n - seed_length)
        x = math.ceil(max(solve(equation, x)))

        y = n - seed_length - 0.5*(x-1)*x

        return S(int(2*x - y))

    password = []
    for i in range(pw_length):
        password.append(S(pw_start + i))
    
    return ''.join(password)

print(part1("input.txt"))