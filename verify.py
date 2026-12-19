"""Exact finite checks for the volume-sixty example. Python 3.10+, no packages."""

from fractions import Fraction
from itertools import product
from math import comb, prod

TABLE = ["55544", "55533", "33110", "21110", "21000"]
WEIGHTS = [(16, 14, 4, 2, 0), (11, 9, 4, 2, 0), (-4, -11, -13, -16, -18)]
AXES = range(3)
SIDE = range(5)
CELLS = list(product(SIDE, repeat=3))
BASIS = list(product(SIDE, repeat=2))
SPECIAL = (3, 3, 0)  # 441 in the paper's one-based indexing


def label(p):
    return "".join(str(i + 1) for i in p)


def occupied(p):
    i, j, k = p
    return int(k < int(TABLE[i][j]))


def margins(values):
    return [[sum(values.get(p, 0) for p in CELLS if p[a] == i)
             for i in SIDE] for a in AXES]


def rank(rows):
    matrix = [list(map(Fraction, row)) for row in rows]
    r = 0
    for j in range(len(matrix[0])):
        pivot = next((k for k in range(r, len(matrix)) if matrix[k][j]), None)
        if pivot is None:
            continue
        matrix[r], matrix[pivot] = matrix[pivot], matrix[r]
        scale = matrix[r][j]
        matrix[r] = [v / scale for v in matrix[r]]
        for k in range(r + 1, len(matrix)):
            factor = matrix[k][j]
            matrix[k] = [x - factor * y for x, y in zip(matrix[k], matrix[r])]
        r += 1
    return r


def aggregates(boundary, m):
    """Enumerate every feasible aggregate on the zero-score cells."""
    columns = [[5*a + p[a] for a in AXES] for p in boundary]
    target = [m * occupied(p) for p in boundary]
    for counts in product(range(m + 1), repeat=len(boundary)):
        diff = [0] * 15
        for col, value, old in zip(columns, counts, target):
            for i in col:
                diff[i] += value - old
        if not any(diff):
            yield dict(zip(boundary, counts))


def lifts(aggregate, axis):
    """For each layer count assignments to the first labeled copy.

    The second copy is determined by subtraction. Off the boundary both
    copies equal the original. Choices in distinct layers are independent.
    """
    def layer_count(k):
        cells = [p for p in aggregate if p[axis] == k]
        target = sum(occupied(p) for p in cells)
        total = 0
        for first in product((0, 1), repeat=len(cells)):
            second = [aggregate[p] - x for p, x in zip(cells, first)]
            if (sum(first) == sum(second) == target
                    and all(x in (0, 1) for x in second)):
                total += 1
        return total

    return prod(layer_count(k) for k in SIDE)


def quantum(axis, delta, totals):
    b, c = [a for a in AXES if a != axis]

    def project(p):
        return p[b], p[c]

    height = {u: sum(occupied(p) for p in CELLS if project(p) == u)
              for u in BASIS}
    gamma = [sum(v > i for v in totals[axis]) for i in range(25)]
    assert sorted(height.values(), reverse=True) == gamma
    matrix = {(u, v): 2 * height[u] * (u == v) for u in BASIS for v in BASIS}
    used = set()
    eigenvalues = []
    labels = []
    for k in SIDE:
        group = [p for p in delta if p[axis] == k]
        assert sum(occupied(p) for p in group) == 1
        # Each variable score block has precisely these projected cells.
        assert {project(p) for p in group} == {
            (i, j) for i, j in BASIS
            if WEIGHTS[b][i] + WEIGHTS[c][j] == -WEIGHTS[axis][k]
        }
        for p in group:
            u = project(p)
            assert height[u] == k + occupied(p)
            matrix[u, u] += delta[p]
        u, v = [project(p) for p in group if abs(delta[p]) == 1]
        assert u[0] != v[0] and u[1] != v[1]
        assert not used.intersection((u, v))
        used.update((u, v))
        labels.append(label(u) + "/" + label(v))
        matrix[u, v] = matrix[v, u] = 1
        assert matrix[u, u] == matrix[v, v] == 2*k + 1
        # Each two-by-two block has eigenvectors (1,1) and (1,-1).
        eigenvalues.extend([matrix[u, u] + 1, matrix[u, u] - 1])
    assert project(SPECIAL) not in used
    eigenvalues.extend(matrix[u, u] for u in BASIS if u not in used)
    assert sorted(eigenvalues, reverse=True) == [2*x for x in gamma]
    assert sum(eigenvalues) == 120
    for index, original_axis in enumerate((b, c)):
        for i, j in BASIS:
            entry = sum(value for (u, v), value in matrix.items()
                        if u[index] == i and v[index] == j
                        and u[1-index] == v[1-index])
            assert entry == 2 * totals[original_axis][i] * (i == j)
    print("  blocks", *labels, "spectrum and both partial traces OK")


def transfer_check(axis, delta):
    """Check all five projector blocks and the kernel used in the sphere proof."""
    b, c = [a for a in AXES if a != axis]
    arrows = []
    seen = set()
    for k in SIDE:
        points = [p for p in delta if p[axis] == k]
        src, = [p for p in points if occupied(p)]
        assert len({p[b] for p in points}) == len(points)
        assert len({p[c] for p in points}) == len(points)
        for p in points:
            assert (p[b], p[c]) not in seen
            seen.add((p[b], p[c]))
            if p != src:
                arrows.append(((src[b], src[c]), (p[b], p[c])))
    matrix = [[int(v[i] == j) - int(u[i] == j) for u, v in arrows]
              for i in (0, 1) for j in SIDE]
    assert len(arrows) == 6 and rank(matrix) == 5
    assert all(sum(row) == 0 for row in matrix)
    if axis == 2:
        assert [(label(u), label(v)) for u, v in arrows] == [
            ("44", "35"), ("44", "53"), ("51", "42"),
            ("32", "41"), ("15", "24"), ("23", "14")]
    print("  disjoint blocks", len(seen), "positions, transfer rank 5")


def count_labeled(delta, axis, m):
    """Count ordered copies by grouped enumeration on the boundary."""
    layer_options = []
    for k in SIDE:
        group = [p for p in delta if p[axis] == k]
        assert sum(occupied(p) for p in group) == 1
        layer_options.append([[int(p[a] == i) - int(src[a] == i)
                               for a in AXES if a != axis for i in SIDE]
                              for p in group
                              for src in group if occupied(src)])
    # Each labeled copy selects one position in each of the five groups.
    # Enumerate the totals per layer before combining layers.
    distributions = []
    for choices in layer_options:
        totals = {}
        for selected in product(choices, repeat=m):
            change = tuple(map(sum, zip(*selected)))
            totals[change] = totals.get(change, 0) + 1
        distributions.append(totals)
    count = 0
    for selection in product(*(d.items() for d in distributions)):
        changes, weights = zip(*selection)
        if all(sum(column) == 0 for column in zip(*changes)):
            count += prod(weights)
    return count


def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    totals = margins({p: occupied(p) for p in CELLS})
    assert totals == [[23, 21, 8, 5, 3], [17, 15, 12, 9, 7], [20, 14, 12, 8, 6]]
    print("margins", totals)
    delta = {}
    for p in CELLS:
        score = sum(WEIGHTS[a][p[a]] for a in AXES)
        sign = 2 * occupied(p) - 1
        assert score * sign >= 0
        if score == 0:
            delta[p] = -sign * (2 if p == SPECIAL else 1)
    assert margins(delta) == [[0] * 5 for _ in AXES]
    print("delta", {label(p): v for p, v in delta.items()})
    r = rank([[int(p[a] == i) for p in delta] for a in AXES for i in SIDE])
    assert len(delta) == 11 and r == 10
    print("boundary cells", len(delta), "rank", r)
    boundary = list(delta)
    one = list(aggregates(boundary, 1))
    two = list(aggregates(boundary, 2))
    assert len(one) == 1 and len(two) == 2
    print("aggregate counts at scales 1 and 2", len(one), len(two))
    for axis in AXES:
        counts = sorted(lifts(aggregate, axis) for aggregate in two)
        assert counts == [1, 32]
        print("height", "xyz"[axis], "labeled double reconstructions", sum(counts))
        quantum(axis, delta, totals)
        transfer_check(axis, delta)
        for m in range(1, 5):
            value = count_labeled(delta, axis, m)
            formula = sum(comb(m, j)**5 * comb(m-j, j) for j in range(m//2 + 1))
            assert value == formula
            print("  scale", m, "labeled arrays", value)


if __name__ == "__main__":
    main()
