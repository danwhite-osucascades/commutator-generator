# Commutator Generator

## Purpose

Currently generates a list of corner commutators and outputs them to a json.

TODO: Add 3 cycle edges as well


## Setup

Install dependencies:

pip install -r requirements.txt

This program uses pycuber:
https://pypi.org/project/pycuber/

pycuber is used to manage the cube state and assess the 3-cycle performed on corners to find the letter pair


## Functionality

By Default, will only return pure commutators (no setup moves)
Pure commutator example:
R U2 R' D R U2 R' D'

Reversed pure comms also included:
D R U2 R' D' R U2 R'

Change the Depth to add setup moves as well
One setup move example:
F R U2 R' D R U2 R' D' F'

If the setup move affects the first/last move of the comm, the moves are combined.
For example, if the setup move is R and the comm starts with R', they cancel each other out, but there's still an R at the end of the comm


## Output

The output json data is organized by the key of the first letter of the solution, with nested keys of second objects.


## Customization

You can change the output file name in main.py via the OUTPUT_FILENAME variable

Change the DEPTH variable in main.py to add setup moves.
- DEPTH = 0 -> Only pure commutators and reversed pure commutators
- DEPTH = 1 -> One setup move added
- DEPTH = 2 -> Two setup moves added
- Anything beyond this will take very long to run (potentially hours)

You can use your own buffer and your own letter scheme. Update letter_scheme.json with your own 

