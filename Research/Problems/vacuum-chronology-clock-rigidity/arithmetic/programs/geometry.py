"""Recheck the finite examples with rational and polynomial arithmetic (Python standard library)."""
from fractions import Fraction as F
from itertools import product
import json


SIGN = (-1, 1, 1, 1)
AXES = range(4)
RADIUS = F(4, 5)


def four_metric(i, j):
    return SIGN[i] if i == j else 0


def curvature_numerators(event, constant, linear, h):
    """Compute sigma^2 R^a_bcd from the differentiated connection of sigma^-2 eta."""
    sigma = constant + sum(b*x for b, x in zip(linear, event))
    sigma += F(h, 2) * sum(s*x*x for s, x in zip(SIGN, event))
    first = [linear[i] + h*SIGN[i]*event[i] for i in AXES]
    second = [[h*four_metric(i, j) for j in AXES] for i in AXES]

    def numerator(a, b, c, derivatives):
        return (-(a == b)*derivatives[c] - (a == c)*derivatives[b]
                + four_metric(b, c)*SIGN[a]*derivatives[a])

    coefficients = {(a,b,c): numerator(a,b,c,first) for a,b,c in product(AXES, repeat=3)}

    def differentiated(a, b, c, k):
        return sigma*numerator(a, b, c, second[k]) - coefficients[a,b,c]*first[k]

    tensor = {}
    for a, b, c, d in product(AXES, repeat=4):
        value = differentiated(a, d, b, c) - differentiated(a, c, b, d)
        for m in AXES:
            value += coefficients[a,c,m]*coefficients[m,d,b] - coefficients[a,d,m]*coefficients[m,c,b]
        tensor[a,b,c,d] = value
    return tensor


def vacuum_check():
    fields = {
        "source": (1, (0,0,0,0), 0),
        "accelerated_image": (1, (0,2,0,0), 2),
        "free_image": (4, (-4,0,0,0), -2),
    }
    grid = list(product((-1,0,1), repeat=4))
    for constant, linear, h in fields.values():
        assert h % 2 == 0
        for event in grid:
            tensor = curvature_numerators(event, constant, linear, h)
            assert all(v == 0 for v in tensor.values())
    # A changed constant preserves a pure-trace Hessian and the positive diamond.
    # At the origin the full scalar vacuum equation now fails.
    changed = curvature_numerators((0,0,0,0), 2, (0,2,0,0), 2)
    ricci = [[sum(changed[a,b,a,d] for a in AXES) for d in AXES] for b in AXES]
    assert ricci == [[12*four_metric(b,d) for d in AXES] for b in AXES]
    return {"metric_normalizations": list(fields), "nodes_per_metric": len(grid),
            "riemann_components_per_node": 256, "degree_in_each_coordinate_at_most": 2,
            "shifted_accelerated_polynomial_sigma_squared_ricci_at_origin": [[int(v) for v in row] for row in ricci]}


def rapidity_ratio(t):
    assert abs(t) < 1
    return (1+t)/(1-t)


def accelerated_elapsed(start, end):
    ratio = rapidity_ratio(end) / rapidity_ratio(start)
    numerator = ratio.numerator
    assert ratio.denominator == 1 and numerator > 0
    assert (numerator & (numerator - 1)) == 0
    return F(20,63) * (ratio.numerator.bit_length() - 1)


def free_elapsed(start, end):
    return 5*(end-start)/((2-start)*(2-end))


def diamond_and_grid_checks():
    """Check interior endpoint exhaustion and count nodes where the rescalings are undefined."""
    diameter = 2*RADIUS
    records = []
    for n in (2, 4, 8, 16, 128):
        endpoint = RADIUS*(1-F(1,n))
        assert 0 < endpoint < RADIUS
        length = 2*endpoint
        assert length < diameter and diameter-length == diameter/n
        records.append({"n": n, "interior_endpoints": [str(-endpoint), str(endpoint)],
                        "length": str(length), "distance_to_supremum": str(diameter-length)})
    zero = {"accelerated_image": 0, "freely_falling_image": 0}
    for t,x,y,z in product((-1, 0, 1), repeat=4):
        accelerated = (1+x)**2 + y*y + z*z - t*t
        free = (2-t)**2 - x*x-y*y-z*z
        zero["accelerated_image"] += (accelerated == 0)
        zero["freely_falling_image"] += (free == 0)
    assert zero == {"accelerated_image": 11, "freely_falling_image": 6}
    return {"central_source_length": str(diameter), "compact_segments": records,
            "source_diameter_supremum": str(diameter), "strict_bound": "segments with two interior endpoints",
            "non_strict_bound": "arbitrary future timelike curves, including the whole central worldline",
            "zero_scale_grid_nodes": zero, "evaluated_at_these_nodes": "polynomial curvature numerators only"}


def check_record(marks, elapsed, agreement_count, diameter_marks):
    assert all(abs(t) < RADIUS for t in (*marks, *diameter_marks))
    source = [b-a for a,b in zip(marks, marks[1:])]
    image = [elapsed(a,b) for a,b in zip(marks, marks[1:])]
    assert all(t > 0 for t in source)
    assert source[:agreement_count] == image[:agreement_count] and source[-1] != image[-1]
    lower = elapsed(*diameter_marks)
    assert lower > 2*RADIUS
    return {"marks": list(map(str,marks)), "source_intervals": list(map(str,source)),
            "image_intervals": list(map(str,image)), "matched_consecutive": agreement_count,
            "source_timelike_diameter_upper": str(2*RADIUS), "target_test_endpoints": list(map(str,diameter_marks)),
            "target_timelike_diameter_lower": str(lower)}


def synchronization_check():
    length = F(2)
    epsilon = F(3,5)
    radius = 3*length/4
    center_time = epsilon*length/8
    remote_shift = epsilon*length/4
    assert length**2 + radius**2 == (5*length/4)**2
    assert 0 < center_time < remote_shift and radius**2 > center_time**2
    send, receive = -radius, radius
    assert receive-send == 2*radius and (send+receive)/2 == 0
    return {"L": str(length), "epsilon": str(epsilon), "remote_radius": str(radius),
            "central_event_time": str(center_time), "remote_T0": "0", "remote_Tepsilon": str(remote_shift),
            "squared_spacelike_separation": str(radius**2 - center_time**2),
            "radar_emission": str(send), "radar_return": str(receive),
            "round_trip_proper_time": str(receive-send), "absolute_principal_curvature_at_center": str(epsilon/length)}


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to verify every assertion.")
    accelerated = check_record((F(-3,7), F(-1,9), F(11,21), F(27,37)), accelerated_elapsed, 2, (F(-7,9),F(7,9)))
    common = check_record((F(-1,2), F(0), F(1,2)), free_elapsed, 1, (F(-3,4),F(3,4)))
    assert accelerated["source_intervals"] == ["20/63", "40/63", "160/777"]
    assert accelerated["image_intervals"] == ["20/63", "40/63", "20/63"]
    assert common["image_intervals"] == ["1/2", "5/6"]
    assert accelerated["target_timelike_diameter_lower"] == "40/21" and common["target_timelike_diameter_lower"] == "24/11"
    response = {"curvature":vacuum_check(), "accelerated_image":accelerated, "freely_falling_image":common,
                "synchronization":synchronization_check(), "domain_and_grid":diamond_and_grid_checks()}
    print(json.dumps(response, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
