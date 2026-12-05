"""Read the two original Lean exports and compare the cubic on independent rational states."""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
TARGET = ROOT / "Verification/affine-incremental-cauchy-evolution/TASK-20261204-0B270886/formal-target"
MODULE = "AEtherFlow.Finite.CauchyEvolution"
THEOREM = MODULE + ".augmented_cubic"
CARRIER = MODULE + ".augmentedCubicStatement"


def read(ref):
    path = (ROOT / ref["path"]).resolve()
    assert path.is_relative_to(ROOT)
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == ref["sha256"]
    return data


def read_export(ref):
    path = (ROOT / ref["path"]).resolve()
    assert path.is_relative_to(ROOT)
    digest = hashlib.sha256()
    local, axioms, count = {}, set(), 0
    with path.open("rb") as stream:
        digest.update(stream.readline())
        for line in stream:
            digest.update(line)
            record = json.loads(line)
            count += 1
            if record["origin"] == MODULE:
                local[record["name"]] = record
            if record["kind"] == "axiom":
                axioms.add(record["name"])
    assert digest.hexdigest() == ref["sha256"]
    return local, axioms, count


def dot(left, right):
    return sum(x*y for x, y in zip(left, right, strict=True))


def cubic(n, b, L, h, c, state, extra):
    a, q = dot(b, n), dot(L, n)

    def symbol(v):
        p, s, density = v[0], v[1:4], v[4]
        return [h*p + dot(L,s) + c*density,
                *(ni*(p + dot(b,s)) - a*si + ti*density for ni,si,ti in zip(n,s,extra)),
                -a*density]

    u = [x+a*y for x,y in zip(symbol(state),state)]
    au = symbol(u)
    return [aa-h*ax-q*x for aa,ax,x in zip(symbol(au),au,u)]


def main():
    lower = json.loads((TARGET / "director-trust-inputs.json").read_bytes())
    equality = json.loads(read(lower["typed_equality"]))
    expression = json.loads(read(lower["declaration"]["elaborated_type"]))["expression"]
    portable, axioms, count_p = read_export(equality["portable_raw"])
    surrogate, with_placeholder, count_s = read_export(equality["surrogate_raw"])
    assert set(surrogate)-set(portable) == {THEOREM} and len(portable) == 10
    assert all(portable[name] == surrogate[name] for name in portable)
    assert axioms == {"propext","Classical.choice","Quot.sound"}
    assert with_placeholder == axioms | {"sorryAx"}
    assert surrogate[THEOREM]["kind"] == "theorem" and surrogate[THEOREM]["universes"] == []
    assert portable[CARRIER]["body"] == surrogate[THEOREM]["type"] == expression
    for span in lower["source_spans"].values():
        lines = read(span["source"]).splitlines(keepends=True)
        selected = b"".join(lines[span["start_line"]-1:span["end_line"]])
        assert hashlib.sha256(selected).hexdigest() == span["span_sha256"]
    assert b"sorry" not in read(lower["portable_source"])
    assert read(lower["surrogate_source"]).count(b"  sorry\n") == 1

    n, b = [2,-1,3], [F(1,5),F(-1,4),F(1,7)]
    state, zero, transverse = [F(2),1,3,-2,3], [0,0,0], [1,2,0]
    assert dot(b,b) < 1 and dot(n,transverse) == 0
    assert cubic(n,b,n,0,F(5,3),state,zero) == [0]*5
    assert cubic(n,b,[2,5,1],F(4,7),F(5,3),state,zero) == [0]*5
    assert cubic(zero,b,n,0,2,state,zero) == [0]*5
    mutant = cubic(n,b,n,0,F(5,3),state,transverse)
    assert any(mutant) and mutant[-1] == 0
    return {"declaration":THEOREM, "shared_module_declarations":len(portable),
            "export_rows":{"portable":count_p,"theorem_carrier":count_s},
            "source_spans_reopened":len(lower["source_spans"]),
            "type_identical_in_both_native_exports":True,"portable_axioms":sorted(axioms),
            "verified_cases":["oblique timelike motion", "arbitrary nonmetric coefficients",
                              "zero spatial covector"],"transverse_mutation":[str(v) for v in mutant],
            "scope":"Target statement and finite controls. The surrogate uses one placeholder."}


if __name__ == "__main__":
    print(json.dumps(main(), sort_keys=True, indent=2))
