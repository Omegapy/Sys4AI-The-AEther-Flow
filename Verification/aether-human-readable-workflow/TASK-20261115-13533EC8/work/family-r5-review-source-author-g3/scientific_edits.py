"""Review-directed text for the seven retained finding groups."""

D18 = (
    "For a neutral structureless test particle of mass $m>0$, the action is $S_(p) = -m c^2 integral upright(d) tau$. "
    "Vary the curve through a smooth family of timelike curves with fixed endpoints. Use the central curve's proper time $tau$ as a common parameter, "
    "write $u$ for its tangent, and let $V$ be the variation field. The varied proper-time element is the speed factor "
    "$sqrt(-g(partial_(tau) gamma, partial_(tau) gamma)) slash c$ times the central parameter increment. "
    "At the central curve, metric compatibility differentiates the squared speed and torsion freedom exchanges the commuting family derivatives. "
    "With $g(u,u)=-c^2$ this gives $delta (upright(d) tau) = - g(u,nabla_(u) V) upright(d) tau slash c^2$. "
    "The action variation is then $m integral g(u,nabla_(u) V) upright(d) tau$. Metric compatibility lets us integrate by parts, "
    "giving $m [g(u,V)]$ evaluated at the endpoints minus $m integral g(nabla_(u) u,V) upright(d) tau$. "
    "The endpoint term vanishes because $V$ is zero there. Smooth fields supported on a compact interior subarc supply arbitrary local test directions. "
    "Sufficiently small variations preserve timelikeness on that subarc. Stationarity, $m>0$ and nondegeneracy of $g$ therefore give $nabla_(u) u=0$. "
    "In coordinates with proper time as the affine parameter this reads"
)

FLRW = (
    "The contracted Bianchi identity and metric compatibility give $nabla_mu T^(mu nu)=0$ on the adopted Einstein equation, "
    "whose coupling is constant and nonzero and whose constant $Lambda$ stays on the geometric side. "
    "Here $T$ is the total matter-side stress, $T^(mu nu)=(rho+p slash c^2)u^mu u^nu+p g^(mu nu)$, "
    "with comoving $u=partial_t$ and $u^nu u_nu=-c^2$. Contract with $-u_nu$. The derivative of the velocity norm vanishes. "
    "Writing a dot for differentiation along $u$, the two terms give $c^2 (dot(rho)+dot(p) slash c^2)+(rho c^2+p)theta$ and $-dot(p)$. "
    "Their sum is $c^2 dot(rho)+(rho c^2+p)theta=0$. Set $theta=3H$ and divide by $c^2$ to obtain the continuity equation."
)

TIDAL = (
    " At the comparison event choose a freely falling central curve whose normalized tangent is instantaneously aligned with static time. "
    "Use the orthonormal spatial axes of that rest frame for the infinitesimal spatial separation $xi$. "
    "In that frame $u^(hat(0))=c$ and the Weyl contraction reduces to $E_(hat(i) hat(j))=C_(hat(i) hat(0) hat(j) hat(0))$. "
    "Ricci flatness identifies this with the corresponding Riemann component. In the static weak-field chart with $x^0=ct$ and vanishing time-space metric components, "
    "the leading $R_(i 0 j 0)$ in the stated convention is $-partial_i partial_j g_(0 0) slash 2$. "
    "The differentiated weak metric $g_(0 0)=-1-2 Phi slash c^2+O(epsilon^2)$ gives the potential Hessian divided by $c^2$. "
    "The spatial frame differs from the leading Euclidean chart axes only at first order, so this frame conversion changes the leading curvature at order $O(epsilon^2 slash L^2)$. "
    "Raising the first spatial index with $delta^(i k)$ at this order gives relative acceleration $-delta^(i k) partial_k partial_j Phi thin xi^j$."
)

CREST = (
    "#block[The cosmological ratio uses the fixed comoving separation of the same endpoints for neighboring crests. "
    "In the oriented, regular radial chart the future null branch has positive $c slash a$. For emission time $t$ and arrival time $t_(R) (t)$, "
    "write the travel integral as the difference of a primitive of $c slash a$ at $t_(R) (t)$ and $t$. "
    "Its derivative is zero because the separation is fixed. The upper endpoint contributes $(c slash a(t_(R) (t))) t_(R)' (t)$ "
    "and the lower endpoint contributes $-c slash a(t)$. Positivity of $c$ and $a$ gives $t_(R)' (t)=a(t_(R) (t)) slash a(t)$. "
    "Comoving cosmic time is proper time, so differentiation of the matched phase label gives $nu_E=nu_R t_(R)' (t)$. "
    "Division uses $nu_R>0$. The argument assumes a regular connecting family on this chart segment.] <task020-crest-clock>"
)


def substitute(text, before, after):
    if before not in text:
        raise ValueError(f"Expected source text: {before!r}")
    return text.replace(before, after)


def group_lapse(text):
    return substitute(substitute(text, "d_f(", "d_(f) ("), "L_c(", "L_(c) (")


def recovery_arrival(text):
    return substitute(text, "t_R(t_E)", "t_(R) (t_E)")


def ratio(text):
    return substitute(text, "a(t_R)", "a(t_(R) (t_E))")


def append_exchange(text):
    return text + " If the matter stress is split into interacting components, each component requires its own exchange equation."


EDITS = {
    (1, "part-0001-material.typ", 301): (
        "test-particle-first-variation", "The action ", lambda text: D18,
    ),
    (1, "part-0002-material.typ", 140): (
        "flrw-energy-projection", "The continuity equation is", lambda text: FLRW,
    ),
    (1, "part-0002-material.typ", 142): (
        "flrw-energy-projection", "These equations, with an equation of state", append_exchange,
    ),
    (1, "part-0002-material.typ", 155): (
        "crest-arrival-notation", "Take a freely propagating", lambda text: substitute(
            substitute(text, "differentiate the fixed comoving separation integral", "write $t_(R) (t_E)$ for the arrival time at emission time $t_E$. Differentiate the fixed comoving separation integral"),
            "a(t_R) slash a(t_E)", "a(t_(R) (t_E)) slash a(t_E)",
        ),
    ),
    (1, "part-0002-material.typ", 156): (
        "crest-arrival-notation", "$ 1 + z", lambda text: substitute(text, "a ( t_(R) )", "a(t_(R) (t_E))"),
    ),
    (1, "part-0002-material.typ", 159): (
        "crest-arrival-notation", "#block[The cosmological ratio", lambda text: CREST,
    ),
    (1, "part-0002-material.typ", 425): (
        "weak-static-tidal-observer", "The factor of $c^2$", lambda text: text.split(" Then $E_")[0] + TIDAL,
    ),
    (1, "part-0004-material.typ", 240): (
        "clock-lapse-notation", "Let $c,a,b$", group_lapse,
    ),
    (1, "part-0004-material.typ", 242): (
        "clock-lapse-notation", "For an ideal clock", lambda text: substitute(text, "d_f(", "d_(f) ("),
    ),
    (1, "part-0004-material.typ", 246): (
        "test-particle-first-variation", "The covariant residual changes", lambda text: (
            "#edition-link(<view-D-particle>, \"part-0001.pdf, Effective dynamics, Test-particle motion\", whole-edition)"
            "[The fixed-endpoint variation] gives the residual $-m integral g(nabla_(u) u,V) upright(d) tau$ "
            "for arbitrary admissible interior test fields in central proper time. The boundary pairing is zero at the fixed endpoints. "
            "Nondegeneracy of the metric turns the vanishing covariant residual into the displayed geodesic equation."
        ),
    ),
    (1, "part-0004-material.typ", 248): (
        "test-particle-first-variation", "Carry out the first variation", lambda text: (
            "Under a general parameter change the covariant residual has both an $alpha^2$ rescaling and a parameter-acceleration term. "
            "The wider parameter-recovery, admissible-curve chain rules and complete formal correspondence remain separate obligations."
        ),
    ),
    (1, "part-0004-material.typ", 590): (
        "geometry-monopole-premise", "Uniform spatial derivative bounds", lambda text: (
            "Uniform spatial derivative bounds on the lapse remainder justify differentiating the weak expansion. Expand $1 slash N$ with $N$ bounded away from zero. "
            "For the leading exterior far-zone monopole of an isolated mass $M>0$ with $G>0$ and $r>0$, "
            "$partial_r Phi=G M slash r^2>0$ gives outward static support and inward leading slow free fall. "
            "#edition-link(<view-R-monopole>, \"part-0002.pdf, Relativistic Recovery, far-zone monopole\", whole-edition)"
            "[The far-zone example] gives the isolated boundary condition. A norm and uniform remainder proof remain to be supplied."
        ),
    ),
    (1, "part-0004-material.typ", 656): (
        "weak-static-tidal-observer", "The weak static curvature expansion", lambda text: (
            "#edition-link(<view-G-deviation>, \"part-0002.pdf, Observer geometry, Geodesic deviation\", whole-edition)"
            "[The local weak static comparison] uses a freely falling central tangent instantaneously aligned with static time in a Ricci-flat region. "
            "The infinitesimal separation is spatial in its orthonormal rest frame, and its first tidal index is raised with the leading Euclidean spatial metric. "
            "The potential Hessian divided by $c^2$ is the leading curvature term under uniform control through two spatial derivatives of the metric remainder."
        ),
    ),
    (1, "part-0004-material.typ", 749): (
        "flrw-energy-projection", "Contract stress conservation with u.", lambda text: (
            "#edition-link(<view-R-continuity>, \"part-0002.pdf, Relativistic Recovery, FLRW continuity\", whole-edition)"
            "[The FLRW continuity argument] contracts total matter-side stress conservation with $-u_nu$. "
            "Constant norm removes the differentiated velocity term and the pressure derivative cancels. With $theta=3H$ the energy balance gives the displayed continuity equation."
        ),
    ),
    (1, "part-0004-material.typ", 751): (
        "flrw-energy-projection", "Contract actual total stress conservation", lambda text: (
            "The written contraction uses the adopted comoving perfect-fluid stress with constant $Lambda$ kept separate. "
            "A distinct interacting split requires component exchange equations. The full formal correspondence retains its own obligations."
        ),
    ),
    (8, "part-0001.typ", 170): (
        "geometry-monopole-premise", "For the isolated Newtonian potential", lambda text: (
            "For an isolated localized mass $M>0$, take $G>0$ and exterior radii $r>0$ large compared with the source size in the stated weak differentiated lapse regime. "
            "With $Phi$ tending to zero at large radius, the leading monopole is $Phi=-G M slash r$. "
            "Its radial derivative $partial_r Phi=G M slash r^2>0$ gives outward static support and inward leading slow free fall. "
            "The locally measured support magnitude is"
        ),
    ),
    (8, "part-0001.typ", 214): (
        "weak-static-tidal-observer", "The factor of $c^(2)$", lambda text: text.split(" Then $E_")[0].replace(
            "the field variation scale.", "a common field variation scale $L$, with bounds $O(epsilon^2 slash L^k)$ at spatial derivative orders $k=0,1,2$."
        ) + TIDAL,
    ),
    (9, "part-0001.typ", 152): (
        "flrw-energy-projection", "The continuity equation is", lambda text: FLRW,
    ),
    (9, "part-0001.typ", 154): (
        "flrw-energy-projection", "These equations, an equation of state", append_exchange,
    ),
    (9, "part-0001.typ", 165): (
        "crest-arrival-notation", "Take a freely propagating", recovery_arrival,
    ),
    (9, "part-0001.typ", 166): (
        "crest-arrival-notation", "#display[$ Delta chi", recovery_arrival,
    ),
    (9, "part-0001.typ", 167): (
        "crest-arrival-notation", "With positive continuous", ratio,
    ),
    (9, "part-0001.typ", 168): (
        "crest-arrival-notation", "#display[$ 1 + z", ratio,
    ),
}

LIMITS = {
    "clock-lapse-notation": "The scalar substitution retains its real domain, closed interval, continuity, derivative and positivity hypotheses. The ideal-clock application retains its differentiability and timelike assumptions. Dependency closure and the piecewise and inverse-clock duties remain open.",
    "test-particle-first-variation": "The local adopted-metric result uses a smooth timelike variation, central proper time, fixed endpoints and a positive test mass. The broader parameter and formal obligations remain open.",
    "crest-arrival-notation": "The frequency ratio retains the regular, oriented monotone connecting branch, fixed comoving endpoints, positive scale factor and clock assumptions. Existence across arbitrary domains or multiple paths requires separate support.",
    "flrw-energy-projection": "The adopted equations and comoving total stress support the continuity identity. The FLRW Einstein components are still inputs to the Friedmann derivation, and a component split requires exchange equations.",
    "weak-static-tidal-observer": "The Hessian is leading order in the stated differentiated weak static Ricci-flat regime at the selected event. The exact deviation law and separate TT comparison retain their own conditions.",
    "geometry-monopole-premise": "The stated directions apply to the leading exterior positive-mass monopole. The lapse-gradient identity and the uniform norm and remainder obligation retain their scope.",
    "foundations-companion-edition": "The four Foundations scientific anchors and formal source statements retain their exact supported status. The active companion's successor edition and the earlier physical record have distinct attribution.",
}
