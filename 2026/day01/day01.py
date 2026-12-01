import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'common'))
from common import open_file, print_and_verify_answer

# Build the list of containers and their counts, and sort in descending order
def build_inventory(containers):
    container_array = {}
    for item in containers:
        item_int = int(item.strip())
        if item_int in container_array:
            container_array[item_int] += 1
        else:
            container_array[item_int] = 1
    return sorted(container_array.items(), key=lambda x: x[1], reverse=True)

# Multiply the IDs of the three most popular items
def run_part_one(mode, expected = None):
    containers = open_file( mode + ".txt")
    container_array = build_inventory(containers)
    multiplied_ids = container_array[0][0] * container_array[1][0] * container_array[2][0]
    print_and_verify_answer(mode, "one", multiplied_ids, expected)

# Multiply the counts of the three LEAST popular items
def run_part_two(mode, expected = None):
    containers = open_file( mode + ".txt")
    container_array = build_inventory(containers)
    multiplied_ids = container_array[-1][0] * container_array[-2][0] * container_array[-3][0]
    print_and_verify_answer(mode, "two", multiplied_ids, expected)

# ADD EXPECTED OUTPUTS TO TESTS HERE 👇
run_part_one("test", 186276)
run_part_one("prod", 138371296)
run_part_two("test", 193050)
run_part_two("prod", 445611491)
# Now run it and watch the magic happen 🪄