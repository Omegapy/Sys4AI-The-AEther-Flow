"""Check the proof-free exported proposition and differentiate smooth polynomial controls."""
import hashlib
import json
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[4]
TARGET = ROOT / "Verification/affine-clock-lift-correspondence/TASK-20261205-BEB6E71F/formal-target"
MODULE = "AEtherFlow.Finite.ClockLiftCorrespondence"
CARRIER = MODULE + ".weightedClebschStatement"
THEOREM = MODULE + ".weighted_clebsch_singular_at_zero"


def checked_bytes(ref):
    path = (ROOT / ref["path"]).resolve()
    assert path.is_relative_to(ROOT)
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == ref["sha256"]
    return data


def exported_module(ref, requested):
    path = (ROOT / ref["path"]).resolve()
    assert path.is_relative_to(ROOT)
    digest = hashlib.sha256()
    owned, axioms = {}, set()
    with path.open("rb") as stream:
        first = stream.readline()
        digest.update(first)
        header = json.loads(first)
        assert header["module"] == MODULE and header["scope"] == "complete-module"
        assert (header["trustLevel"], header["extensions"], header["initializers"], header["plugins"]) == (0, False, False, [])
        assert header["selected"] == requested
        optional = {name[1:] for name in requested if name.startswith("?")}
        assert set(header["missing"]) <= optional
        for count, line in enumerate(stream, start=1):
            digest.update(line)
            row = json.loads(line)
            assert not row["unsafe"] and not row["partial"]
            if row["kind"] == "axiom":
                axioms.add(row["name"])
            if row["origin"] == MODULE:
                assert row["name"] not in owned
                owned[row["name"]] = row
    assert digest.hexdigest() == ref["sha256"]
    assert sorted(owned) == header["owned_declarations"]
    return owned, axioms, count, len(header["missing"])


def inspect_type(request):
    equality = json.loads(checked_bytes(request["typed_equality"]))
    spec = json.loads(checked_bytes(request["declaration"]["elaborated_type"]))
    inventory = json.loads(checked_bytes(request["dependency_inventory"]))
    requested = json.loads(checked_bytes(inventory["qualified_request"]))
    assert {name for name in requested if not name.startswith("?")} == {THEOREM, CARRIER}
    portable, axioms, n_portable, no_missing = exported_module(equality["portable_raw"], [CARRIER])
    isolated, test_axioms, n_isolated, optional_absent = exported_module(equality["surrogate_raw"], requested)
    assert no_missing == 0
    assert sorted(axioms) == ["Classical.choice", "Quot.sound", "propext"]
    assert test_axioms == axioms | {"sorryAx"}
    assert set(isolated) == set(portable) | {THEOREM} and THEOREM not in portable
    assert all(row == isolated[name] for name, row in portable.items())
    assert isolated[THEOREM]["kind"] == "theorem" and isolated[THEOREM]["universes"] == []
    expression = portable[CARRIER]["body"]
    assert expression == isolated[THEOREM]["type"] == spec["expression"]
    assert "sorryAx" in isolated[THEOREM]["dependencies"]
    assert b"sorry" not in checked_bytes(request["portable_source"])
    assert checked_bytes(request["surrogate_source"]).count(b"  sorry\n") == 1
    names = []
    cursor = expression
    while cursor[0] == "forallE":
        names.append(cursor[1][-1])
        cursor = cursor[3]
    assert names[:10] == ["w", "a", "b", "dw", "da₁", "da₂", "da₃", "db₁", "db₂", "db₃"]
    assert len(names) == 12
    for span in request["source_spans"].values():
        lines = checked_bytes(span["source"]).splitlines(keepends=True)
        selected = b"".join(lines[span["start_line"] - 1:span["end_line"]])
        assert hashlib.sha256(selected).hexdigest() == span["span_sha256"]
    return {"declaration": THEOREM, "portable_rows": n_portable, "surrogate_rows": n_isolated,
            "shared_owned_rows": len(portable), "input_binders": names[:10], "hypotheses": 2,
            "portable_axioms": sorted(axioms), "identical_elaborated_type": True,
            "isolated_surrogate_placeholder": True, "missing_optional_selectors": optional_absent,
            "verified_source_spans": len(request["source_spans"])}


def differentiate_controls():
    xyz = sp.Matrix(sp.symbols("x y z"))
    x, y, z = xyz
    origin = dict.fromkeys(xyz, 0)
    weight = -2 + x - 2*y + 3*z

    def jet(p, q, w=weight):
        grad_p = sp.Matrix([p.diff(v) for v in xyz])
        grad_q = sp.Matrix([q.diff(v) for v in xyz])
        field = w * grad_p.cross(grad_q)
        return field.subs(origin), field.jacobian(xyz).subs(origin)

    p = x + y*z + x**2/2
    q = 3*p + (y**2 + 2*z**2)/2 + x*y*z
    value, derivative = jet(p, q)
    assert value.is_zero_matrix and derivative.rank() == 2 and derivative.det() == 0
    changed_column = derivative.copy()
    changed_column[:, 0] = sp.Matrix([1, 0, 0])
    assert changed_column.det() == 8
    regular_value, regular_jet = jet(x + x*z, y + 2*y*z)
    assert regular_value == sp.Matrix([0, 0, -2]) and regular_jet.det() == -24
    weight_zero_value, weight_zero_jet = jet(x + x*z, y + 2*y*z, weight + 2)
    assert weight_zero_value.is_zero_matrix and weight_zero_jet.rank() == 1
    both_flat_value, both_flat_jet = jet(x**2 + z**2, y**2 + y*z)
    assert both_flat_value.is_zero_matrix and both_flat_jet.is_zero_matrix
    eta = sp.symbols("eta")
    signed = sp.diag(eta/3, eta/3, -2*eta/3).det()
    assert signed == -2*eta**3/27
    return {"rank_two_zero": {"gradients": ["grad p(0) = (1,0,0)", "grad q(0) = (3,0,0)"],
                              "jacobian": [[int(v) for v in row] for row in derivative.tolist()], "rank": 2},
            "changed_first_column_determinant": int(changed_column.det()),
            "nonzero_field_determinant": int(regular_jet.det()),
            "vanishing_weight_rank": weight_zero_jet.rank(),
            "both_gradients_vanish_rank": both_flat_jet.rank(),
            "signed_diagonal_determinants": [str(signed.subs(eta, i)) for i in [-sp.Rational(1,8), 0, sp.Rational(1,8)]]}


if __name__ == "__main__":
    request = json.loads((TARGET / "director-trust-inputs.json").read_bytes())
    print(json.dumps({"type": inspect_type(request), "independent_controls": differentiate_controls()},
                     indent=2, sort_keys=True))
