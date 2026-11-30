#set document(title: "Does general relativity select an observer flow?")
#set page(paper: "a4", margin: (left: 24mm, right: 24mm, top: 20mm, bottom: 21mm), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt, lang: "en")
#set par(leading: 0.63em, spacing: 0.7em)
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 16pt)
#show heading.where(level: 2): set text(size: 12.5pt)
#let tr = math.op("tr")
#let ric = math.op("Ric")
#let id = math.upright("I")
#let diag = math.op("diag")
#let d = math.upright("d")

#text(size: 24pt, weight: "bold")[Does general relativity select#linebreak()an observer flow?]
#v(0.35em)

A time orientation distinguishes future from past. Does it also tell us which worldlines represent observers at rest? In Minkowski vacuum a single symmetry rules out any choice of observer that all isometries respect. Total matter can break this symmetry. On a nondegenerate perfect-fluid region we construct the unique future observer who measures zero energy flux. Spacetime curvature selects the same observer when Einstein’s equation relates it to that matter. This distinction bears on a proposed Æther with its own order of change. How far can one infer such a flow when one starts with general relativity (GR)?

= What must a choice of observer respect? <domain>

Consider a smooth, connected, globally hyperbolic four-dimensional spacetime with Lorentzian metric $g$ of signature $(-,+,+,+)$. Use $c=1$, zero cosmological constant and fixed coupling $kappa>0$. A time orientation $o$ chooses a connected component of the timelike cone at every event. Any continuous future timelike field can represent that choice. Replacing the representative by another in the same cones leaves the input $(g,o)$ unchanged.

An observer flow here is a smooth future unit field $F$, with $g(F,F)=-1$. Its integral curves are the worldlines. A rule for assigning it must agree with restriction to admissible open regions. For every time-orientation-preserving isometry $f$ of the supplied data it must satisfy $d f_x F(x)=F'(f(x))$. In particular, any symmetry fixing an event must fix the chosen vector there. We also test two larger inputs, one supplying the total stress tensor and another supplying a particular observer field.

Chronology specifies which events a future timelike curve can join. A time-orientation-preserving isometric diffeomorphism transports such curves in both directions, globally or between the compared regions with their *intrinsic* chronology. If both regions are causally convex, ambient causal curves with endpoints there also stay inside, so this compares their ambient chronology. A covering local isometry need not reflect chronology between specified lifts. Global hyperbolicity guarantees a smooth Cauchy temporal function. Choosing one with past timelike gradient would supply an observer by normalizing its negative gradient. Existence leaves the choice open @bernal[theorem 1.1].

= One vacuum symmetry rules out a universal choice <vacuum>

On Minkowski space use null coordinates $r=t+x$, $s=t-x$. The squared norm is $-r s+y^2+z^2$. The map $B(r,s,y,z)=(2r,s/2,y,z)$ preserves this quadratic form and hence, by polarization, the metric. On future timelike vectors both null components are positive, a property preserved by $B$ and its inverse. The constant metric solves the vacuum field equations and its constant-time hyperplanes are Cauchy. At the origin covariance would require $B F(0)=F(0)$. Both null components of a fixed vector vanish, leaving squared norm $y^2+z^2>=0$. Thus every timelike candidate is excluded. This single spacetime and symmetry suffice for the whole class, even for rules allowed to inspect the global metric.

#pagebreak()
= How total stress picks out an observer <stress>

Suppose the *total* stress $T$ has perfect-fluid form on a nonempty open region. Thus there exist smooth density $rho$, pressure $p$ and a unit timelike field $w$ such that
$ T=(rho+p) w^♭⊗w^♭+p g, quad g(w,w)=-1, quad H=rho+p != 0. $
Here $w^♭=g(w,dot)$. The rule receives $(g,o,T)$. The decomposition certifies the domain of the rule and its velocity is hidden from the input. Choose the sign of $w$ to be future in the proof.

A future unit observer $v$ measures energy density $E(v)=T(v,v)$. Write $A=g^(-1)T$ for the associated linear map. The spatial projection of the energy current $-A v$ into $v^perp$ is the measured flux $q(v)$. Since $gamma=-g(w,v)>0$, direct contraction gives
$ E(v)=H gamma^2-p, quad q(v)=-A v-E(v)v=H gamma(w-gamma v). $
The flux vanishes for $v=w$. Conversely $q(v)=0$ forces $w=gamma v$ because $H$ and $gamma$ are nonzero. The unit norms and future signs give $gamma=1$. This identifies the unique zero-flux observer even for negative $H$.

To recover that observer from the actual input, note that $A$ has eigenvalue $-rho$ on the line of $w$ and eigenvalue $p$ on its spacelike orthogonal hyperplane. The trace-free part $S=A-tr(A)id/4$ therefore has eigenvalues $-3H/4$ and $H/4$ with multiplicities one and three. Its traces determine the signed gap and the projector onto the timelike line.
$ Q=tr(S^2)=3H^2/4, quad J=tr(S^3)=-3H^3/8, quad H=-2J/Q, $
$ p=(tr(A)+H)/4, quad P=(p id-A)/H=id/4-S/H=-w⊗w^♭. $
For any local future timelike probe $v$, $P v=-g(w,v)w$ is a positive multiple of $w$. The stress-input map $F_T$ returns $(P v)/sqrt(-g(P v,P v))$. All future probes give the same answer, including different representatives of the time orientation. The denominators stay nonzero and smooth local choices agree on overlaps. This yields a smooth field on the region. Tensor conjugation, traces and future normalization commute with isometries and restriction.

= Where Einstein’s equation enters <curvature>

For metric input $(g,o)$, form $A_g=g^(-1)G$ with $G=ric-(R/2)g$. On a nonempty open region where $A_g$ has a simple timelike eigenline and a common eigenvalue on the three-dimensional spacelike complement, the same construction gives a geometric map $F_g$. Membership requires this eigenstructure. A nonzero $Q_g$ by itself certifies too little.

Now suppose the metric and the independently specified matter satisfy $G=kappa T$. Then $S_g=kappa S$, $Q_g=kappa^2 Q$, $J_g=kappa^3 J$ and $H_g=kappa H$. The projector is unchanged, so $F_(g) (g,o)=F_(T) (g,o,T)$ on their common Einstein-solution domain. Einstein’s equation is the premise that identifies the geometric eigenline with the physical matter’s rest frame. Krongos and Torre give more general geometrization conditions that reconstruct a perfect-fluid velocity dyad up to sign. The future component here supplies the sign @krongos[§2, theorem 1 and corollary 1].

#pagebreak()
= Two spacetimes where both rules apply <models>

== A static closed universe

Use $M=RR times S^3$ and $g=-d t^2+L^2 h$, where $L>0$ is a length and $h$ is the round metric of the unit three-sphere. Let $partial_t$ be future and use the curvature sign for which the sphere has positive sectional curvature. The product connection has zero temporal and mixed curvature. With spatial sectional curvature $1/L^2$, the Ricci components are $R_(i j)=2 g_(i j)/L^2$ and $R_(t a)=0$, hence $R=6/L^2$. It follows that
$ G_(t t)=3/L^2, quad G_(t i)=0, quad G_(i j)=-g_(i j)/L^2. $
A fluid with $w=partial_t$, $rho=3/(kappa L^2)$ and $p=-1/(kappa L^2)$ satisfies every component of $G=kappa T$. Its gap $H=2/(kappa L^2)>0$, even though the pressure is negative. The timelike projector returns $partial_t$ throughout the model.

Along a causal curve elapsed $t$ bounds spatial distance. A finite endpoint of $t$ would give a spatial limit on the complete round sphere and an extension of the curve. Thus every inextendible causal curve meets each time slice exactly once. An exact check in stereographic coordinates uses $D=1+|x|^2$ and spatial metric $4L^2 delta_(i j)/D^2$. The cleared curvature expressions have degree at most two. Values at the origin, six signed coordinate vectors and three pairwise sums determine every coefficient, giving $D^2 R_(i j)=8delta_(i j)$. A separate calculation checked the nine polynomials and recovered the field after mixing the time and spatial coordinates.

== Expanding radiation with vanishing scalar curvature

Take $M=(0,infinity)times RR^3$ with $g=a^2(-d eta^2+d x^2+d y^2+d z^2)$, $a=eta/L$, and increasing $eta$ future. The coordinates and $L>0$ have length units. This is the pure-radiation branch of the spatially flat solution in @ellis[§4.3.2, eq. (110) in the authors’ arXiv version]. Writing $cal(H)=a'/a=1/eta$, one finds $R_(0 0)=-3cal(H)'$, $R_(i j)=(cal(H)'+2cal(H)^2)delta_(i j)$ and $R_(0 i)=0$. Thus
$ R_(a b)=diag(3,1,1,1)/eta^2, quad R=0, quad G_(a b)=R_(a b). $
With $w=a^(-1)partial_η$, $rho=3/(kappa a^2 eta^2)$ and $p=rho/3$, the fluid gives $T_(0 0)=a^2 rho$, $T_(i j)=a^2 p delta_(i j)$ and $T_(0 i)=0$. All field-equation components agree for every $eta>0$. Both selectors recover $a^(-1)partial_η$. Vanishing scalar curvature here coexists with a nonzero Einstein tensor and a distinguished rest observer.

Conformal time bounds the spatial coordinate distance along causal curves. A finite interior endpoint of $eta$ would allow extension in $RR^3$, so each positive-$eta$ slice is Cauchy. These two globally hyperbolic solutions exhibit nonempty domains for both constructions. Their arguments cover the full indicated regions.

#pagebreak()
= A supplied observer and a degenerate fluid <controls>

Giving the rule a smooth future timelike field $V$ supplies a positive ray at every event. That ray contains one unit vector,
$ F_(V) (g,o,V)=V/sqrt(-g(V,V)). $
Positive rescaling leaves it unchanged. The field is smooth and transforms covariantly under isometries preserving the supplied data. Distinct future directions can represent the same time orientation. If each is supplied as $V$, the two normalizations give distinct observers. In vacuum an isometry moving $V$ is outside the symmetry group of the enlarged input. Uniqueness here is within the supplied ray.

When $H=rho+p=0$, the total stress reduces to $T=p g$. Every future unit observer measures zero flux because $A=p id$. Einstein’s equation gives $g^(-1)G=kappa p id$ as well. The timelike eigenline loses its distinction and the trace ratio has a zero denominator. At an isolated degenerate point this is a pointwise failure of the two algebraic rules. On a degenerate region it holds at each event. A more specialized geometry might carry other curvature information, or a solution from neighboring nondegenerate data might extend smoothly. The vacuum obstruction rules out a universal fallback throughout the stated class.

== Checking what the sign and the equation contribute

A separate calculation used expanding flat dust, an example suggested in the common background. In fixed length units take $a=eta^2$, $eta>0$. Then $g^(-1)G=eta^(-6)diag(-12,0,0,0)$. The pressureless fluid with $rho=12/(kappa eta^6)$ and $w=eta^(-2)partial_η$ satisfies the full tensor equation and supplies a third rest-frame check. The flat dust solution is discussed in @ellis[§4.3.1(d)].

A pointwise test in an orthonormal tangent frame instead prescribes $rho=7/3$, $p=-1/6$ and $u=(5/3,4/3,0,0)$. This future unit velocity is tilted relative to the frame’s time axis. For the mixed total stress $A=(rho+p)u⊗u^♭+p id$, the exact check gives $A u=-rho u$. Its recovered rank-one projector obeys $P^2=P$ and $P u=u$. Setting $p=-rho$ makes $A$ scalar. The inputs are a tangent metric and a stress tensor. The check supplies no curvature tensor or second rest observer. The common-domain comparison with curvature is the argument on page 2.

Before the two independent candidate arguments were read, the AI project director committed a separate four-case calculation. For a flat scale factor $a=eta^n$ in fixed length units, put $D=a^2 eta^2$. The two Friedmann components and the curvature scalar yield
$ kappa rho=3n^2/D, quad kappa p=(2n-n^2)/D, quad R=6n(n-1)/D. $
The cases $n=1,-1/2,-1,0$ test radiation, a negative gap, nonzero stress proportional to $g$, and vacuum, respectively. In the negative-gap case $T(k,k)=H g(w,k)^2<0$ for every nonzero null $k$. That example lies beyond the null energy condition. At $n=-1$ the field equation still has zero cosmological constant.

The input to those controls was explicitly $T=G/kappa$. Their agreement tests the algebra under that input relation. At $kappa=5$ and $eta=1,4,9$, exact arithmetic checked 48 future-unit projections and 24 scalar-stress cases. A separate calculation recovered all 48 listed density, pressure, gap and scalar-curvature values. Identifying a rest frame for independently supplied matter relies on the common-domain argument on page 2.

#pagebreak()
= Two inequivalent freely falling flows in one vacuum <decorations>

Different constant inertial fields in Minkowski spacetime can be related by a global boost. There is a stronger test. Can the same metric support two future unit fields that remain inequivalent even when an isometry may transport one to the other? Treat $(g,W)$ as the data for this question. The field $W$ is now part of the model being compared.

On all of Minkowski $RR^4$ fix $L>0$. Let $chi=x/L$, $C=cosh chi$ and $S=sinh chi$, and define
$ U=partial_t, quad V=C partial_t+S partial_y. $
Both fields are smooth, future directed and unit because $C>0$ and $C^2-S^2=1$. Along a $V$-worldline, $x=x_0$ and $z=z_0$ are constant. With proper time $lambda$, the other coordinates are
$ t(lambda)=t_0+lambda cosh(x_0/L), quad y(lambda)=y_0+lambda sinh(x_0/L). $
The velocity is constant along each worldline. These are straight geodesics for every real $lambda$, one through every event. The same holds for $U$. Each field defines a complete freely falling congruence on the full spacetime.

An isometry preserves the Levi-Civita connection, so the scalar
$ I(W)=(nabla_a W_b)(nabla^a W^b) $
is an invariant of the metric together with the field. The parallel field has $I(U)=0$. For $V$, only differentiation in the $x$ direction contributes. The derivative equals $(S partial_t+C partial_y)/L$, hence $I(V)=(-S^2+C^2)/L^2=1/L^2$. This measures transverse variation between worldlines. Each observer’s own acceleration vanishes because $V^x=0$. Since the invariant values differ everywhere, no isometry between any two nonempty open regions can transport the restricted $U$ to the restricted $V$.

The distinction has a physical qualification. Put $alpha=V^♭=-C d t+S d y$. Then
$ alpha ∧ d alpha=-(1/L)d t ∧ d x ∧ d y. $
By Frobenius, $V$ has vorticity and fails hypersurface orthogonality. The other covector $U^♭=-d t$ is closed. The example uses the entire boundaryless spacetime and its rapidity grows unbounded as $|x|$ increases. Prescribing irrotational flow, boundary data or an asymptotic rest frame poses another problem. Restricting the fields can shorten worldlines even though the local invariant still distinguishes them.

These are *test-observer* fields. The invariant depends on the supplied field as well as on the metric. To turn the distinction into competing physical predictions one would have to specify what carries the field, how matter couples to it and which measurement detects it. The director proposed this pair only after the two original candidates and their first assessments. A subsequent independent scientific assessment checked its worldlines, invariant, Frobenius test and polynomial identities.

#pagebreak()
= What the reverse result says about Æther-Flow <scope>

The original physical proposal starts with a smooth four-manifold and an intrinsic order of change whose mathematical type is still open. This study starts from the other end. Spacetime geometry, time orientation and timelike normalization are supplied by GR. On its nondegenerate perfect-fluid sector ($H=rho+p != 0$), they identify a rest observer for total matter when the input contains the stress, or when Einstein’s equation identifies it from curvature. The empty flat model permits inequivalent test flows yet supplies no natural choice. Identifying a physically prior Æther would require a typed source variable, a correspondence between source events and trajectories and spacetime observers, and an evolution and coupling law.

The earlier paper _Can a regular flow determine a spacetime light cone?_ added a regular parameterized vector field $X$ to the bare source @forward[pp. 1–4]. Its first two pages use a homogeneous symmetry to obstruct a natural Lorentzian conformal class. Page 3 transports that obstruction to every regular bare-flow germ and distinguishes the clock- and volume-enriched classes, where the homogeneous example excludes a universal rule. Page 4 compares different spatial rulers with the same volume. The positive construction on page 3 supplies a smooth clock covector $tau$ normalized by $tau(X)=1$, a positive definite spatial metric $h$ on $ker tau$, and a positive conversion speed $c_0$. Projecting along $X$ gives $P v=v-tau(v)X in ker tau$ and
$ g(v,w)=h(P v,P w)-c_0^2 tau(v)tau(w). $
This formula uses the supplied clock, spatial lengths and speed. A forward physical theory would also need to recover clock and light propagation laws and gravitational dynamics. The two studies delimit specific input classes. More general source constructions remain open.

== What the machine-checked result covers <formal>

The Lean theorem concerns the fixed vector in the vacuum proof. For every real $r,s,y,z$, if $y^2+z^2<r s$, then $(r+r,s/2,y,z)!=(r,s,y,z)$. This covers timelike vectors in either cone at any normalization. Equality in the first coordinate would force $r=0$, contradicting $y^2+z^2>=0$. The timelike tuple $(1,1,0,0)$ realizes the hypothesis. The spacelike tuple $(0,0,1,0)$ is a fixed control.

Lean 4.34.0 rechecked the compiled declaration in fresh-kernel mode. The exported type matched the frozen proposition and all 6,585 imported declarations in the 6,586-row closure matched the trusted export. The logical axioms were #raw("propext"), #raw("Classical.choice") and #raw("Quot.sound"). The replay uses the same pinned Lean implementation. The isometry, Cauchy slices, naturality implication, fluid maps, complete worldlines and their physical interpretation have the written arguments and scientific assessments described here.

Two earlier attempts to register the theorem exposed evidence errors. The first target and source model listed different ordered assumptions. The second aligned those lists but imported a historical publication tied to an older runtime helper. The accepted formal record keeps the full scientific question, reviewed against the original, and a single current helper. A reader can replay the accepted proof directly and inspect the preserved history separately. The mathematical statement stayed the same throughout.

#pagebreak()
= Sources and reproduction <sources>

The two candidate derivations and their first reviews were produced by separate AI participants. Both candidates received the same question. Their common leads included Minkowski vacuum, a rational boost, the perfect-fluid sector, a supplied-observer control, expanding dust and the three external publications below. Both used the same null-coordinate dilation. One developed the invariant projector and the static closed fluid. The other used an observer’s energy flux and expanding radiation. Each was assessed before its reviewer saw the other verdict or the later supplements. Review clarified the chronology comparison, the role of Einstein’s equation, and the precise way to reproduce the serialized arithmetic.

Alex authorized the reverse research direction, its mandate and autonomous workflow. The AI research team supplied the arguments, computations, internal assessments and manuscript preparation. The AI manager contributed the expanding dust calculation and the pointwise tilted-stress check on page 4. The latter is the function #raw("fluid_tensor") in #raw("arithmetic/dust.py"). The director’s precommitted power-law tests and later nonparallel congruence have separate provenance. These checks document the performance of this particular workflow. Neither an empirical observation nor a human comprehension test was part of the result.

From this paper’s folder, open #raw("../flow-symmetry-conformal-geometry/note.pdf") for the earlier five-page forward study. Its editable source is #raw("note.typ") in the same folder as that PDF. The present study directory contains the editable paper, bibliography, a register of eight principal claims and the separate finite theorem, and the original arithmetic sources. From the project root the two commands in its README replay the arithmetic and the finite proof. The arithmetic command also runs from a copy of the study with Python’s standard library. The Lean command uses the prepared local compiler and mathlib, compiles the portable module, and runs the project-side entry that prints its type and axioms. Its optional record check also reopens the qualified proof and declaration evidence in this checkout.

The accepted theorem is #raw("noTimelikeFixedBoost") in the portable module #raw("AEtherFlow.GRBenchmark.VacuumObserverBoost"). The project’s #raw("ObserverSelection.lean") imports that module. The portable file reproduces the bytes examined by the formal checker. The ranges, scientific classifications and sources for claims A1–A8 are recorded alongside the edition.

#bibliography("references.bib", style: "apa", title: [References])
