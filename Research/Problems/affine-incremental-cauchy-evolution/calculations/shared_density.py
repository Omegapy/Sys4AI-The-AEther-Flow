"""Check how a shared density embeds the complete 316-coordinate symbol into independent blocks."""
import json

DIRECTION = (2, -1, 3)
WAVES = 60
DENSITY = 4 * WAVES
SIZE = 316
# Fifteen base wave variables are followed by three sets of fifteen spatial derivatives.
COUPLINGS = [0] * 15 + [
    direction * (field + 1) if field < 10 else 0
    for direction in DIRECTION
    for field in range(15)
]

def dot(left, right):
    return sum(x * y for x, y in zip(left, right))


def full_scaled_symbol(state, *, altered=False):
    """Use B=4A for Minkowski metric and b=(1/4,1/4,0), so 4 b·n=1."""
    out = [0] * SIZE
    density = state[DENSITY]
    for field, coupling in enumerate(COUPLINGS):
        offset = 4 * field
        momentum, sx, sy, sz = state[offset:offset + 4]
        out[offset] = 4 * (2 * sx - sy + 3 * sz + coupling * density)
        longitudinal = 4 * momentum + sx + sy
        out[offset + 1:offset + 4] = [2 * longitudinal - sx, -longitudinal - sy, 3 * longitudinal - sz]
    if altered:
        out[4 * 15 + 1] += 4 * density
    out[DENSITY:] = [-v for v in state[DENSITY:]]
    return out


def embedded(state):
    result = []
    for field in range(WAVES):
        result.extend(state[4 * field:4 * field + 4])
        result.append(state[DENSITY])
    return result + state[DENSITY + 1:]


def independent_blocks(extended):
    out = []
    for field, coupling in enumerate(COUPLINGS):
        p, *s, d = extended[5 * field:5 * field + 5]
        momentum = 4 * (dot(DIRECTION, s) + coupling * d)
        spatial = [n * (4 * p + dot((1, 1, 0), s)) - v for n, v in zip(DIRECTION, s)]
        out.extend([momentum, *spatial, -d])
    return out + [-x for x in extended[5 * WAVES:]]


def polynomial(state, *, altered=False):
    first = [x + y for x, y in zip(full_scaled_symbol(state, altered=altered), state)]
    twice = full_scaled_symbol(full_scaled_symbol(first, altered=altered), altered=altered)
    return [x - 224 * y for x, y in zip(twice, first)]


def main():
    for index in range(SIZE):
        basis = [0] * SIZE
        basis[index] = 1
        assert embedded(full_scaled_symbol(basis)) == independent_blocks(embedded(basis))
        assert not any(polynomial(basis))
    density_basis = [0] * SIZE
    density_basis[DENSITY] = 1
    failed = [(i, value) for i, value in enumerate(polynomial(density_basis, altered=True)) if value]
    assert failed
    print(json.dumps({
        "basis_vectors_checked": SIZE,
        "wave_blocks": WAVES,
        "nonzero_density_columns": sum(c != 0 for c in COUPLINGS),
        "independent_coordinates_after_embedding": 5 * WAVES + SIZE - DENSITY - 1,
        "unscaled_cubic": "(X+1/4)(X^2-14)",
        "ordered_multiplicities_left_material_right": [60, 196, 60],
        "altered_transverse_density_forcing_residual_on_density_basis": failed,
    }, sort_keys=True))


if __name__ == "__main__":
    main()
