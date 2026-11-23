"""Scoped narrative edits at the admitted Typst source lines."""

TT_STATIONARITY = (
    "Vary the reduced action and integrate by parts with the stated vanishing boundary terms. "
    "After the nonzero overall coefficient is removed, stationarity says that "
    "$timedotdot(h)^(upright(\"TT\")) - c^2 nabla^2 h^(upright(\"TT\"))$ pairs to zero with admissible TT variations. "
    "For a fixed nonzero spatial Fourier mode, the operator preserves the two TT polarizations because it commutes with the flat divergence and trace. "
    "Choose the two orthogonal polarization tensors displayed above. Their positive squared norms give a nondegenerate pairing on the amplitudes. "
    "Vary each time-dependent amplitude independently with compact temporal support in the boundary-admissible mode. "
    "The fundamental lemma applied to each amplitude then makes its residual zero. "
)
TT_LIMIT = (
    "The residual for a time Fourier factor is $(-omega^2 + c^2 abs(bold(k))^2)$ times the polarization amplitude. "
    "At least one nonzero amplitude is required to set the multiplier to zero. With a vanishing multiplier the residual vanishes for either polarization. "
    "The checked scalar identity concerns this last equivalence. Extending stationarity to a pointwise equation on a full field requires a separating admissible TT test space on that domain. The unreduced curvature variation also remains open."
)
STATIC_CHECK = (
    "On an interval with a positive twice continuously differentiable lapse, the only nonzero connection entries up to lower-index symmetry are "
    "$Gamma^t_(t x) = Gamma^t_(x t) = N' slash N$ and $Gamma^x_(t t) = c^2 N N'$. "
    "In the stated curvature convention $R^x_(t x t) = partial_x Gamma^x_(t t) - Gamma^x_(t t) Gamma^t_(x t) = c^2 N N''$. "
    "The terms proportional to $N'^2$ cancel. The $t,x$ block has one independent curvature component, and the flat $y,z$ directions give zero in the Ricci contraction. Thus $R_(t t) = R^x_(t x t)$. "
    "The static velocity has $u^t = 1 slash N$, giving $R_(mu nu) u^mu u^nu = c^2 N'' slash N$. "
    "Using the volume density $c N$, the divergence is $(c N)^(-1) partial_x (c N a^x)$, yielding the same value. "
    "Together these computations give"
)
TT_CURVATURE = (
    "Write $gamma_(i j)=g_(i j)$ for the spatial metric in the displayed TT coordinates. "
    "Here $Gamma^i_(t t)=0$ and $Gamma^i_(j t)=frac(1,2)(gamma^(-1) dot(gamma))^(i)_(j)$. "
    "With the stated curvature order the relevant terms are "
    "$R^i_(t j t)=-partial_t Gamma^i_(j t)-Gamma^i_(k t) Gamma^k_(j t)$. "
    "Use $partial_t gamma^(-1)=-gamma^(-1) dot(gamma) gamma^(-1)$ before lowering the first index. This gives "
    "$R_(i t j t)=-frac(1,2)timedotdot(gamma)_(i j)+frac(1,4)(dot(gamma) gamma^(-1) dot(gamma))_(i j)$. "
    "The stated derivative bounds make the product of first time derivatives and the twice differentiated metric remainder second order in amplitude, with inverse time squared units. "
    "In the Ricci-flat wave case the Weyl component equals this Riemann component. Contract with the chosen $u=partial_t$ and divide by $c^2$ to obtain"
)

# One-line replacements preserve all predecessor source line coordinates.
EDITS = {
    (1, "part-0001-material.typ", 501): (
        "tt-stationarity", "Variation gives", TT_STATIONARITY +
        "On this mode $timedotdot(h)^(upright(\"TT\"))_(i j) - c^2 nabla^2 h^(upright(\"TT\"))_(i j) = 0$. "
        "A Fourier mode proportional to $e^(i ( bold(upright(k)) dot.op bold(upright(x)) - omega t ))$ therefore satisfies",
    ),
    (1, "part-0001-material.typ", 505): (
        "tt-stationarity", "#block[In the reduced action", f"#block[{TT_LIMIT}] <task020-dispersion>",
    ),
    (2, "part-0001.typ", 152): (
        "tt-stationarity", "Vary the reduced density", TT_STATIONARITY +
        "The resulting equation on this mode is",
    ),
    (2, "part-0001.typ", 159): (
        "tt-stationarity", "#block[In the reduced action", f"#block[{TT_LIMIT}] <task020-dispersion>",
    ),
    (1, "part-0004-material.typ", 119): (
        "tt-stationarity", "Integrate the reduced action",
        "Part 1, Quadratic radiative action and its implications, separates the two residual amplitudes by independent admissible variations on a nonzero spatial mode. The plane-wave second derivatives give the multiplier -ω²+c²|k|². Nonzero amplitude cancels and nonzero wave number makes the squared frequency positive.",
    ),
    (1, "part-0002-material.typ", 377): ("static-ricci", "Its static congruence has", STATIC_CHECK),
    (8, "part-0001.typ", 177): ("static-ricci", "Its static congruence has", STATIC_CHECK),
    (1, "part-0004-material.typ", 602): (
        "static-ricci", "For the one-dimensional lapse",
        "Part 2, An explicit check of Raychaudhuri, computes the lapse connection and shows that the only contributing curvature component yields c²N″/N after observer normalization. The divergence is N inverse times the derivative of N a^x and yields the same value. Linear lapse makes the curvature vanish on this patch. A formal encoding of this calculation remains open.",
    ),
    (1, "part-0004-material.typ", 604): (
        "static-ricci", "Calculate Christoffel/",
        "Formalize the connection, curvature and divergence calculation on the positive lapse interval and retain the flat-product and observer hypotheses.",
    ),
    (1, "part-0002-material.typ", 441): ("tt-curvature", "The curvature calculation gives", TT_CURVATURE),
    (8, "part-0001.typ", 228): ("tt-curvature", "The curvature calculation gives", TT_CURVATURE),
    (1, "part-0004-material.typ", 674): (
        "tt-curvature", "The leading curvature component",
        "Part 2, Shear, strain, and a weak gravitational wave, derives the signed Riemann component from the TT connection. Vacuum and the observer normalization give the stated electric curvature term and the c squared scale. The result is conditional on the stated derivative estimates. A differentiable weak-family model and uniform bound remain open.",
    ),
    (1, "part-0004-material.typ", 680): (
        "tt-curvature", "Insert the first-order electric curvature",
        "Part 2, Shear, strain, and a weak gravitational wave, inserts the signed first-order electric curvature in the Ricci-flat deviation equation. The c squared cancels and contraction with local separation scales the remainder by its norm. The small-separation and weak-amplitude bounds require the exact shared model.",
    ),
    (8, "part-0001.typ", 268): (
        "geometry-continuity-contraction", "#block[For homogeneous comoving matter",
        "#block[For homogeneous comoving matter in this model, contract $nabla_mu T^(mu nu) = 0$ with $-u_nu$, where $u^nu u_nu = -c^2$. The signed contraction gives $c^2 dot(rho) + (rho c^2 + p) theta = 0$. With $theta = 3H$, division by $c^2$ gives $dot(rho) + 3 H (rho + p slash c^2) = 0$. The equation applies to the conserved total matter stress with constant $Lambda$ treated separately. A proposed split into interacting components needs its own exchange equations.] <geometry-continuity-obligation>",
    ),
}
