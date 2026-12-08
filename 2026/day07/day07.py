import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'common'))
from common import open_file, print_and_verify_answer


def run_part_one(mode, expected = None):
    locations = []
    raw_location_data = open_file( mode + ".txt")
    for location in raw_location_data:
        locations.append(location.strip())

    relevant_locations = []

    # find SHOVEL and which 

    print(locations)
    print_and_verify_answer(mode, "one", None, expected)

def run_part_two(mode, expected = None):

    print_and_verify_answer(mode, "two", None, expected)

# ADD EXPECTED OUTPUTS TO TESTS HERE 👇
run_part_one("test", 0)
run_part_one("prod", 0)
run_part_two("test", 0)
run_part_two("prod", 0)
# Now run it and watch the magic happen 🪄