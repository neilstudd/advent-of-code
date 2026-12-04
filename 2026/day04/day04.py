import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'common'))
from common import open_file, print_and_verify_answer

def find_smallest_loop(barcode):
    best_loop_size = len(barcode)
    for loop_size in range(1, len(barcode) + 1):
        valid_wrap = True
        for offset in range(loop_size):
            expected_char = None
            for i in range(offset, len(barcode), loop_size):
                char = barcode[i]
                if char != '?':
                    if expected_char is None:
                        expected_char = char
                    elif char != expected_char:
                        valid_wrap = False
                        break
            if not valid_wrap:
                break
        if valid_wrap:
            return loop_size
    return best_loop_size

def run_part_one(mode, expected = None):
    barcodes = open_file( mode + ".txt")
    max_instructions = 0
    for barcode in barcodes:
        max_instructions += find_smallest_loop(barcode.strip())
    print_and_verify_answer(mode, "one", max_instructions, expected)

def run_part_two(mode, expected = None):
    barcode_with_linebreaks = open_file( mode + ".txt")
    mega_barcode = ''.join(line.strip() for line in barcode_with_linebreaks)
    max_instructions = find_smallest_loop(mega_barcode)
    print_and_verify_answer(mode, "two", max_instructions, expected)

# ADD EXPECTED OUTPUTS TO TESTS HERE 👇
run_part_one("test", 16)
run_part_one("prod", 0)
run_part_two("test2", 16)
run_part_two("prod", 1640)
# Now run it and watch the magic happen 🪄