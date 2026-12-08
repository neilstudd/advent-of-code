import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'common'))
from common import open_file, print_and_verify_answer

def run_part_one(mode, expected = None):
    data = open_file( mode + ".txt")
    seed = data[0].split(":")[1].strip()
    pw_start = int(data[1].split(":")[1].strip())
    pw_length = int(data[2].split(":")[1].strip())
    still_padding = True
    n = 1
    while still_padding:
        token_to_append = seed[n-1:n+n-1][::-1]
        seed = seed + token_to_append
        n += 1
        still_padding = False if len(seed) > pw_start + pw_length else True            
    password = seed[pw_start-1:pw_start+pw_length-1]
    print_and_verify_answer(mode, "one", password, expected)

def run_part_two(mode, expected = None):

    print_and_verify_answer(mode, "two", None, expected)

# ADD EXPECTED OUTPUTS TO TESTS HERE 👇
run_part_one("test", "dceacbed")
run_part_one("prod", "wwqbhmqjcgmbhjcg")
run_part_two("test", 0)
run_part_two("prod", 0)
# Now run it and watch the magic happen 🪄