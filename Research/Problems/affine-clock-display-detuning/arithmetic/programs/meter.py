"""Independent RK4 evolution in volume y for the original four mechanical coordinates."""
import json
from math import exp, log, pi, sin

REFERENCE = log(17/3)/3
OMEGA = 2*pi*(513/4)/REFERENCE


def force(state, spring):
    q, display, p, pointer_momentum = state
    elastic = spring*(q-display)
    return p, pointer_momentum, -q-elastic, -display+elastic


def moved(z, coefficient, dz):
    return tuple(x + coefficient*v for x, v in zip(z, dz))


def advance(z, h, g0, gh, g1, spring):
    # The absolute carrier phase advances at speed g. These stages operate on
    # physical coordinates, not on diagonal modes or a formula for the display.
    a = force(z, spring)
    b = force(moved(z, h*g0/2, a), spring)
    c = force(moved(z, h*gh/2, b), spring)
    d = force(moved(z, h*gh, c), spring)
    return tuple(x + h*(g0*u + 2*gh*(v+w) + g1*s)/6
                 for x, u, v, w, s in zip(z, a, b, c, d))


def energy(z, spring):
    q, pointer, p, big_p = z
    return (p*p + big_p*big_p + q*q + pointer*pointer
            + spring*(q-pointer)**2)/2


def rate(y, signed_gamma):
    f = (y*y-1)**2/(y*y+1)**3
    return OMEGA*(1+signed_gamma*f)/(3*(y+0.5))


def simulate(signed_gamma, delta, alpha, steps):
    spring = ((2+delta)**2-1)/2
    z = (0., 0., 1., 0.5)
    for _ in range(512):
        z = advance(z, 2*pi*alpha/512, 1., 1., 1., spring)
    thresholds = (-0.05, 0., 0.05)
    ticks = {h: [] for h in thresholds}
    snapshots = {}
    min_speed = 1.
    max_energy_error = abs(energy(z, spring)-5/8)
    y = 1.
    cycles = alpha
    for key, rel, subdivisions in (("early", -1/2500, steps),
                                   ("ideal", 0., max(32, steps//1024)),
                                   ("late", 1/2500, max(32, steps//1024))):
        end = (3*exp(3*REFERENCE*(1+rel))-1)/2
        step = (end-y)/subdivisions
        start = y
        for i in range(subdivisions):
            left, mid, right = start + i*step, start+(i+0.5)*step, start+(i+1)*step
            g0, gh, g1 = (rate(v, signed_gamma) for v in (left, mid, right))
            new = advance(z, step, g0, gh, g1, spring)
            increment = step*(g0+4*gh+g1)/(12*pi)
            if z[1] < new[1]:
                for h in thresholds:
                    if z[1] < h <= new[1]:
                        fraction = (h-z[1])/(new[1]-z[1])
                        ticks[h].append(cycles+fraction*increment)
                        min_speed = min(min_speed, z[3]+fraction*(new[3]-z[3]))
            max_energy_error = max(max_energy_error, abs(energy(new, spring)-5/8))
            cycles += increment
            z = new
        y = end
        snapshots[key] = [len(ticks[h]) for h in thresholds]
    periods = [b-a for a, b in zip(ticks[0.], ticks[0.][1:])]
    return dict(gamma=signed_gamma, delta=delta, start_fraction=alpha,
                counts=snapshots, min_upward_internal_speed=min_speed,
                zero_threshold_period_range_in_fundamental_cycles=[min(periods), max(periods)],
                max_energy_error=max_energy_error, final_state=z)


def controls():
    # Two end detunings and both start limits are paired with every readout
    # threshold and all three stop times. The nominal preparation is also run.
    cases = [(g, d, a) for g in (0., -0.5, 0.5)
             for d in (-1/256, 1/256) for a in (0.15, 0.35)]
    cases += [(g, 0., 0.25) for g in (0., -0.5, 0.5)]
    rows = []
    largest_change = 0.
    for g, delta, alpha in cases:
        coarse = simulate(g, delta, alpha, 65536)
        fine = simulate(g, delta, alpha, 131072)
        expect = {0.: 128, -0.5: 125, 0.5: 131}[g]
        assert coarse["counts"] == fine["counts"]
        assert all(cs == [expect]*3 for cs in fine["counts"].values())
        assert fine["min_upward_internal_speed"] > 5/16
        assert fine["max_energy_error"] < 1e-7
        discrepancy = max(abs(x-y) for x, y in zip(fine["final_state"], coarse["final_state"]))
        largest_change = max(largest_change, discrepancy)
        fine["mesh_refinement_state_change"] = discrepancy
        rows.append(fine)
    return dict(independent_variable="y=a^3", state=["omega*q","omega*Q","p","P"],
                method="Classical RK4 on the coupled four-coordinate equations with numerical whole-seed flow.",
                resolutions=[65536,131072], stop_times="early, ideal, late in units of relative t*/2500",
                thresholds=[-0.05,0,0.05], max_state_change=largest_change,
                accumulated_rate_control="Simpson integration in y records crossing phases; tick counts use sampled Q only.",
                method_limit="The analytic phase-window argument certifies the continuum and excludes missed or tangential events.",
                shifted_unit_cycle_residual_at_positive_detuning=-sin(2*pi/256)/(4*(2+1/256)),
                cases=rows)


if __name__ == "__main__":
    print(json.dumps(controls(), indent=2))
