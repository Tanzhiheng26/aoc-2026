from collections import deque

def read_input(file):
    with open(file, "r") as f:    
        return f.read().strip().split()

def get_output(input, button):
    button = button[1:-1] # remove brackets
    if button == "oct":
        return int(oct(input)[2:])
    elif button == "bksp":
        return input // 10
    elif '*' in button:
        return input * int(button[1:])
    elif '/' in button:
        return input // int(button[1:])
    elif '->' in button:
        a = button[0]
        b = button[3]
        return int(str(input).replace(a, b))
    else:
        return input * 10 + int(button)

def part1(input_file):
    buttons = read_input(input_file)
    num_set = set([0])
    queue = deque([0])

    for _ in range(3):
        for _ in range(len(queue)):
            input = queue.popleft()
            for button in buttons:
                output = get_output(input, button)
                num_set.add(output)
                queue.append(output)

    return sum(num_set)

def part2(input_file):
    buttons = read_input(input_file)
    num_set = set([0])
    stack = [0]

    while stack:
        input = stack.pop()
        for button in buttons:
            output = get_output(input, button)
            if len(str(output)) > 4 or output in num_set:
                continue
            num_set.add(output)
            stack.append(output)

    return sum(num_set)

print(part2("input.txt"))