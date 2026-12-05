import sys, os, re, itertools
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'common'))
from common import open_file, print_and_verify_answer
from collections import deque

def press_button(current_number, button):
    if button.startswith("*"):
        return current_number * int(button[1:])
    elif button.startswith("/"):
        return current_number // int(button[1:])
    elif "->" in button:
        old_num, new_num = [int(x) for x in button.split("->")]
        return int(str(current_number).replace(str(old_num), str(new_num)))
    elif button == "oct":
        return int(oct(current_number)[2:])
    elif button == "bksp":
        if current_number == 0 or len(str(current_number)) == 1:
            return 0
        else:
            return int(str(current_number)[:-1])
    else:
        if current_number == 0: 
            return int(button)
        else:
            return int(f"{current_number}{int(button)}")

def press_button_combo(button_combo):
    current_number = 0
    for button in button_combo:
        current_number = press_button(current_number, button)
    return current_number

def run_part_one(mode, expected = None):
    button_data = open_file( mode + ".txt")
    buttons = re.findall(r"\[(.*?)\]", button_data[0])
    button_combos = [list(combo) for combo in itertools.product(buttons, repeat=3)]
    numbers_reached = []
    for button_combo in button_combos:
        output = press_button_combo(button_combo)
        if output not in numbers_reached:
            numbers_reached.append(output)
        sum_of_all = sum(numbers_reached)
    print_and_verify_answer(mode, "one", sum_of_all, expected)

def run_part_two(mode, expected = None):
    button_data = open_file( mode + ".txt")
    buttons = re.findall(r"\[(.*?)\]", button_data[0])
    numbers_reached = {0}
    numbers_to_test = deque([0])
    while numbers_to_test:
        starting_number = numbers_to_test.popleft()        
        for button in buttons:
            result = press_button(starting_number, button)
            if result < 10000 and result not in numbers_reached:
                numbers_reached.add(result)
                numbers_to_test.append(result)
    sum_of_all = sum(numbers_reached)
    print_and_verify_answer(mode, "two", sum_of_all, expected)

# ADD EXPECTED OUTPUTS TO TESTS HERE 👇
run_part_one("test", 4268)
run_part_one("prod", 25445)
run_part_two("test", 35332647)
run_part_two("prod", 38265882)
# Now run it and watch the magic happen 🪄