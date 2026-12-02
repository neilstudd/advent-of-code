import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'common'))
from common import open_file, print_and_verify_answer

def calculate_steps(start_pos, end_pos):
    steps_to_traverse = "roygbvroygbv"
    start_index = steps_to_traverse.index(start_pos)
    end_index = steps_to_traverse.index(end_pos, start_index + 1)
    return abs(end_index - start_index)

def rearrange_program(program):
    reconstituted_program = ""
    for char in "rvbgyo":
        char_count = program.count(char)
        reconstituted_program += char * char_count
    return reconstituted_program

def run_part_one(mode, expected = None):
    start_pos = "r"
    steps_taken = 0
    program = open_file( mode + ".txt")[0]    
    for char in program:
        next_pos = char
        steps_taken += calculate_steps(start_pos, next_pos)
        start_pos = next_pos
    print_and_verify_answer(mode, "one", steps_taken, expected)

def run_part_two(mode, expected = None):
    start_pos = "r"
    steps_taken = 0
    program = open_file( mode + ".txt")[0]
    reconstituted_program = rearrange_program(program)
    for char in reconstituted_program:
        next_pos = char
        steps_taken += calculate_steps(start_pos, next_pos)
        start_pos = next_pos
    print_and_verify_answer(mode, "two", steps_taken, expected)

# ADD EXPECTED OUTPUTS TO TESTS HERE 👇
run_part_one("test", 16)
run_part_one("prod", 3926)
run_part_two("test2", 103)
run_part_two("prod", 6259)
# Now run it and watch the magic happen 🪄