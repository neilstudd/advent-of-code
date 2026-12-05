import sys, os, re, itertools
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'common'))
from common import open_file, print_and_verify_answer

def press_buttons(button_combo):
    current_number = 0
    for button in button_combo:
        if button.startswith("*"):
            current_number = current_number * int(button[1:])
        elif button.startswith("/"):
            current_number = current_number // int(button[1:])
        elif "->" in button:
            old_num, new_num = [int(x) for x in button.split("->")]
            current_number = int(str(current_number).replace(str(old_num), str(new_num)))
        elif button == "oct":
            current_number = int(oct(current_number)[2:])
        elif button == "bksp":
            if current_number == 0 or len(str(current_number)) == 1:
                current_number = 0
            else:
                current_number = int(str(current_number)[:-1])
        else:
            if current_number == 0: 
                current_number = int(button)
            else:
                current_number = int(f"{current_number}{int(button)}")
    return current_number

def run_part_one(mode, expected = None):
    button_data = open_file( mode + ".txt")
    buttons = re.findall(r"\[(.*?)\]", button_data[0])
    button_combos = [list(combo) for combo in itertools.product(buttons, repeat=3)]
    numbers_reached = []
    for button_combo in button_combos:
        output = press_buttons(button_combo)
        if output not in numbers_reached:
            numbers_reached.append(output)
        sum_of_all = sum(numbers_reached)
    print_and_verify_answer(mode, "one", sum_of_all, expected)

def run_part_two(mode, expected = None):
    # Nope
    print_and_verify_answer(mode, "two", None, expected)

# ADD EXPECTED OUTPUTS TO TESTS HERE 👇
run_part_one("test", 4268)
run_part_one("prod", 25445)
run_part_two("test2", 0)
run_part_two("prod", 0)
# Now run it and watch the magic happen 🪄