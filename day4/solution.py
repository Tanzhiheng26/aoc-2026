def read_input(file):
    barcodes = []
    
    with open(file, "r") as f:    
        for line in f:
            barcode = line.strip()
            barcodes.append(barcode)
        
    return barcodes

def get_shortest_instruction(barcode):
    for i in range(1, len(barcode) + 1):
        instruction = ['?'] * i
        is_valid = True
        for j in range(len(barcode)):
            if barcode[j] != '?':
                if instruction[j % i] == '?':
                    instruction[j % i] = barcode[j]
                elif instruction[j % i] != barcode[j]:
                    is_valid = False
                    break
        if is_valid:
            return instruction

def part1(input_file):
    barcodes = read_input(input_file)
    ans = 0

    for barcode in barcodes:
        ans += len(get_shortest_instruction(barcode))
                
    return ans

def part2(input_file):
    barcode = ''.join(read_input(input_file))
    return len(get_shortest_instruction(barcode))

# print(part2("input.txt"))