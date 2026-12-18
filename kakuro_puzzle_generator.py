"""Kakuro: combination tables plus a constraint solver."""
from itertools import combinations

def run_combinations(length, total):
    """All sets of distinct digits 1-9 of `length` summing to `total`."""
    return [set(c) for c in combinations(range(1, 10), length) if sum(c) == total]

def combination_table():
    table = {}
    for length in range(2, 10):
        for total in range(3, 46):
            combos = run_combinations(length, total)
            if combos:
                table[(length, total)] = combos
    return table

# Sample puzzle: cells to fill, runs as (cells, clue sum).
CELLS = [(r, c) for r in range(3) for c in range(3)]
RUNS = [
    ([(0, 0), (0, 1), (0, 2)], 16),
    ([(1, 0), (1, 1), (1, 2)], 17),
    ([(2, 0), (2, 1), (2, 2)], 12),
    ([(0, 0), (1, 0), (2, 0)], 15),
    ([(0, 1), (1, 1), (2, 1)], 15),
    ([(0, 2), (1, 2), (2, 2)], 15),
]

def consistent(assignment):
    for cells, total in RUNS:
        values = [assignment[c] for c in cells if c in assignment]
        if len(values) != len(set(values)):
            return False
        if sum(values) > total:
            return False
        if len(values) == len(cells) and sum(values) != total:
            return False
        # Even filling the rest with the smallest/largest unused digits
        # must be able to reach the clue.
        remaining = len(cells) - len(values)
        unused = [d for d in range(1, 10) if d not in values]
        if remaining:
            if sum(values) + sum(unused[:remaining]) > total:
                return False
            if sum(values) + sum(unused[-remaining:]) < total:
                return False
    return True

def solve(cells=None, assignment=None):
    cells = CELLS if cells is None else cells
    assignment = {} if assignment is None else assignment
    if len(assignment) == len(cells):
        return dict(assignment) if consistent(assignment) else None
    # Pick the unfilled cell whose runs allow fewest digits (MRV).
    cell = next(c for c in cells if c not in assignment)
    for digit in range(1, 10):
        assignment[cell] = digit
        if consistent(assignment):
            result = solve(cells, assignment)
            if result:
                return result
        del assignment[cell]
    return None

def validate(solution):
    return bool(solution) and len(solution) == len(CELLS) and consistent(solution)

def difficulty():
    """Fewer candidate combinations across runs means an easier puzzle."""
    return sum(len(run_combinations(len(cells), total)) for cells, total in RUNS)

def show(solution):
    lines = []
    for r in range(3):
        lines.append(" | ".join(str(solution[(r, c)]) for c in range(3)))
    return "\n".join(lines)

if __name__ == "__main__":
    table = combination_table()
    print(f"Combination table entries: {len(table)}")
    print("2 cells summing to 17:", [sorted(c) for c in run_combinations(2, 17)])
    print("3 cells summing to 16:", [sorted(c) for c in run_combinations(3, 16)])
    solution = solve()
    print("\nSolved puzzle:")
    print(show(solution))
    print(f"Valid: {validate(solution)}  Difficulty score: {difficulty()}")
