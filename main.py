from cube import Cube
from comms import get_all_combos, get_commutators_from_combo
import json

OUTPUT_FILENAME = "commutators.json"
DEPTH = 1

def main() -> None:
    combos = get_all_combos()
    comms = []

    for combo in combos:
        # depth will add setup moves to commutator
        comms.extend(get_commutators_from_combo(combo, max_depth=DEPTH))

    output_json = {}

    solved_cube = Cube()

    for comm in comms:
        c = solved_cube.copy()
        c.perform_algo(comm)
        commLetters = c.get_comm()

        if commLetters:
            sol_1 = commLetters[1]
            sol_2 = commLetters[0]

            if sol_1 not in output_json:
                output_json[sol_1] = {}

            if sol_2 not in output_json[sol_1]:
                output_json[sol_1][sol_2] = []

            output_json[sol_1][sol_2].append(comm)

        del c

    write_json(output_json)

def write_json(data):
    with open(OUTPUT_FILENAME, "w") as f:
        f.write(json.dumps(data, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
