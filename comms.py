
from typing import List, Dict
from cube import Layer, Rotation, Turn

LAYERS: List[Layer] = [Layer.U, Layer.R, Layer.F, Layer.D, Layer.L, Layer.B]

def get_all_combos() -> List[Dict[str, Layer]]:
    combos = []
    for b in LAYERS:
        c = b.opp()
        for a in LAYERS:
            if a != b and a != c and a.opp() != b and a.opp() != c:
                combos.append({"A": a, "B": b, "C": c})
    return combos


def add_setups(comm, available_layers, depth, max_depth) -> List[List[Turn]]:
    if depth >= max_depth:
        return []

    results = []
    for move in get_all_moves(available_layers):
        new_comm = [move] + comm + [move.get_opposite()]
        results.append(new_comm)
        
        results.extend(add_setups(new_comm, available_layers, depth + 1, max_depth))
    return results


def get_commutators_from_combo(combo, max_depth=1) -> List[str]:
    side_a = combo["A"]
    side_b = combo["B"]
    side_c = combo["C"]

    a_possible = [Turn(side_a, Rotation.CW), Turn(side_a, Rotation.CCW)]
    b_possible = [Turn(side_b, Rotation.CW), Turn(side_b, Rotation.CCW), Turn(side_b, Rotation.HALF)]
    c_possible = [Turn(side_c, Rotation.CW), Turn(side_c, Rotation.CCW), Turn(side_c, Rotation.HALF)]

    base_comms = []
    for a in a_possible:
        for b in b_possible:
            for c in c_possible:
                chunk_1 = [a, b, a.get_opposite(), c]
                chunk_2 = [a, b.get_opposite(), a.get_opposite(), c.get_opposite()]
                base_comms.append(chunk_1 + chunk_2)

    all_comms = []
    for comm in base_comms:
        # depth 0
        all_comms.append(comm)
        # deeper variants
        all_comms.extend(add_setups(comm, LAYERS, 0, max_depth))

    simplified = [simplify_moves(x) for x in all_comms]

    # add reversed variants: reverse the order and invert every move, then simplify
    reversed_seqs = []
    for seq in simplified:
        inv_rev = [m.get_opposite() for m in reversed(seq)]
        reversed_seqs.append(simplify_moves(inv_rev))

    # merge originals and reversed, avoiding duplicates (compare by string form)
    combined = simplified.copy()
    seen = {" ".join(str(m) for m in s) for s in combined}
    for seq in reversed_seqs:
        key = " ".join(str(m) for m in seq)
        if key not in seen:
            combined.append(seq)
            seen.add(key)

    simplified = combined
    return [" ".join(str(move) for move in seq) for seq in simplified]


def simplify_moves(moves) -> List[Turn]:
    simplified = []
    for move in moves:
        if simplified and simplified[-1].side == move.side:
            prev = simplified.pop()
            combined = combine_turns(prev, move)
            if combined: 
                simplified.append(combined)
        else:
            simplified.append(move)
    return simplified


def combine_turns(t1: Turn, t2: Turn) -> Turn:
    mapping = {
        (Rotation.CW, Rotation.CCW): None,
        (Rotation.CCW, Rotation.CW): None,
        (Rotation.CW, Rotation.CW): Turn(t1.side, Rotation.HALF),
        (Rotation.CCW, Rotation.CCW): Turn(t1.side, Rotation.HALF),
        (Rotation.HALF, Rotation.HALF): None,
        (Rotation.HALF, Rotation.CW): Turn(t1.side, Rotation.CCW),
        (Rotation.HALF, Rotation.CCW): Turn(t1.side, Rotation.CW),
        (Rotation.CW, Rotation.HALF): Turn(t1.side, Rotation.CCW),
        (Rotation.CCW, Rotation.HALF): Turn(t1.side, Rotation.CW),
    }
    return mapping.get((t1.rot, t2.rot))


def get_all_moves(layers) -> List[Turn]:
    output = []
    for layer in layers:
        output.append(Turn(layer, Rotation.CW))
        output.append(Turn(layer, Rotation.CCW))
        output.append(Turn(layer, Rotation.HALF))
    return output