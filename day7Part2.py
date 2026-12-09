with open("day7input.txt", "r") as file:
    lines = [line.strip() for line in file if line.strip()]

vars_set = set()
eqs_x = []
eqs_y = []

for line in lines:
    words = line.split()
    if words[1] == "is" and words[2] == "at":
        A = words[0]
        x, y = map(int, words[3].split(','))
        vars_set.add(A)
        eqs_x.append(({A: 1.0}, float(x)))
        eqs_y.append(({A: 1.0}, float(y)))
    elif words[1] == "is" and words[3] == "from":
        A, B = words[0], words[4]
        dx, dy = map(int, words[2].split(','))
        vars_set.update([A, B])
        eqs_x.append(({A: 1.0, B: -1.0}, float(dx)))
        eqs_y.append(({A: 1.0, B: -1.0}, float(dy)))
    elif words[1] == "is" and words[2] == "between" and words[4] == "and":
        M, A, B = words[0], words[3], words[5]
        vars_set.update([M, A, B])
        coeffs = {}
        for v, c in [(M, 2.0), (A, -1.0), (B, -1.0)]:
            coeffs[v] = coeffs.get(v, 0.0) + c
        eqs_x.append((coeffs, 0.0))
        eqs_y.append((coeffs.copy(), 0.0))

def solve_system(eqs, target="X"):
    variables = sorted(vars_set)
    idx = {v: i for i, v in enumerate(variables)}
    n = len(variables)
    mat = []
    for coeffs, rhs in eqs:
        row = [0.0] * (n + 1)
        for v, c in coeffs.items():
            row[idx[v]] = c
        row[n] = rhs
        mat.append(row)

    pivot_row = 0
    for col in range(n):
        sel = next((r for r in range(pivot_row, len(mat)) if abs(mat[r][col]) > 1e-9), None)
        if sel is None:
            continue
        mat[pivot_row], mat[sel] = mat[sel], mat[pivot_row]
        div = mat[pivot_row][col]
        mat[pivot_row] = [val / div for val in mat[pivot_row]]
        for r in range(len(mat)):
            if r != pivot_row and abs(mat[r][col]) > 1e-9:
                factor = mat[r][col]
                mat[r] = [mat[r][c] - factor * mat[pivot_row][c] for c in range(n + 1)]
        pivot_row += 1

    target_col = idx[target]
    for r in range(pivot_row):
        if abs(mat[r][target_col] - 1.0) < 1e-9:
            return round(mat[r][n])
    return None

print((solve_system(eqs_x, "X"), solve_system(eqs_y, "X")))