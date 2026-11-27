#set document(title: "Independent scientific review of the balance candidate")
#set page(paper: "us-letter", margin: (x: 0.82in, y: 0.72in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt, lang: "en")
#set par(leading: 0.64em)
#show math.equation: set text(font: "New Computer Modern Math")
#set heading(numbering: none)
#let Cof = math.op("cof")
#let diag = math.op("diag")
#show heading.where(level: 1): set text(size: 20pt)
#show heading.where(level: 2): set text(size: 13pt)

= Independent review of the balance candidate <review>

Candidate 6 · TASK-20261127-FEC7F73D · Execution generation 1 · Round 1

The candidate supports a classification by tuning. On its admitted near-rest
state neighborhood, a third physical mode shares the two elastic shear
wavefronts exactly when the scalar kinetic coefficients are positive constants
with the specified speed ratio over the realized volume-ratio interval. The
remaining longitudinal-connected mode is separated in the matched setting.
The rotationally invariant, shift-invariant splitting law refutes protection
by those symmetries in the agreed class. The exact-version scientific review
passes.

This review follows TRD-20261127-FCA59028 revision 2 and the frozen approved
PLAN-20261127-6E1D15BC revision 2. The independent derivation in
#raw("first-check.typ") was sealed before the candidate was opened. The actual
reviewer was the native #raw("check_balance") process, session
#raw("01a21ea4-343a-7df0-8760-a1d55e888621"), with inherited
#raw("gpt-6.2-sol / max") settings. The opening assignment supplied the target path and digest
without drafting exchanges, candidate content or other verdicts. Colocated
#raw("review.json") binds the native role, baseline, candidate and actual
check records by SHA-256.

== Law, compatibility and evolution <evolution-review>

The material event, density, fixed elastic constants, smooth $a,b>0$ and
derivative-free $V$ in §§1–2 reproduce the frozen open construction. Both
coefficients multiply squared scalar derivatives in a density per reference
volume. Their respective units are pressure times $T^2/[phi]^2$ and
pressure times $L^2/[phi]^2$. The adopted GR benchmark supplies a target
for comparison. The material clock and Euclidean reference enter as
assumptions of the local elastic–scalar model. This covers REQ-001.

In §2 the nominal stress includes the scalar kinetic and gradient
contributions with opposite signs, and includes $V_J$ in the volume stress.
A constant compatible placement makes that stress spatially uniform for
a homogeneous scalar. The scalar ordinary differential equation can pass
through an event with zero scalar velocity and gradient even when its
potential has a nonzero force there. A stationary constant scalar instead
requires $V_phi=0$ along the corresponding placement. With $V=0$ the
displayed affine control solutions allow both scalar derivatives to vary
independently, and their loads are $P N$ and $b G ⋅ N$. The cutoff data
supply arbitrary small compatible jets, so the general local argument
covers shears, stretches and the independent derivatives. Uniformly
bounded characteristic speeds provide an interior interval free from
the separate boundary preparations. This covers REQ-002.

I reproduced the symmetric first-order structure in §3. Subtracting the
rest-matched constant multiple of $J-1$ changes the variational boundary
term. The Piola identity leaves the bulk equations valid on the
gradient-compatible manifold, and the physical loads are computed from
the original law. The modification cancels the determinant Hessian at rest.
The remaining spatial form has positive terms from $mu$, the longitudinal
increment $alpha_"r">0$ and $b(1)>0$. The kinetic matrix is positive as well.
For each spatial direction the velocity block is the sum of two transposed
Hessian blocks. The off-diagonal gradient blocks are transposes because
$S_(i j)^top=S_(j i)$. Thus $diag(M,S,I_4)$ defines a uniform positive time
matrix on the compact interior of the chosen state neighborhood.

Taylor's Proposition 5.2.A applies to this system with symmetric spatial
matrices and smooth coefficients on the flat reference torus. The
three-dimensional threshold is $s>5/2$. The candidate supplies
$y(0)$ in $H^(s+1)$ and $v(0)$ in $H^s$, so the initial first-order state
belongs to $H^s$. I checked the compatibility identity by solving the
positive $S$ block for $partial_t Y_j=partial_j v$ and comparing with
$partial_t y=v$. Sobolev embedding and short-time continuity preserve the
positive margins and $J>0$. This supports local evolution and continuous
dependence. Finite-wavelength or long-time stability for arbitrary $V$
has separate hypotheses. This covers REQ-003. @taylor1991

== Principal modes and physical preparations <mode-review>

For $xi ⋅ X-omega t$, direct linearization gives the same off-diagonal
coefficient from both equations, $m=a' theta omega+b'(G ⋅ xi)$. The two
minus signs from the time-derivative symbol and the kinetic derivative of
stress give the first plus sign. The spatial coupling supplies the second.
The rank-one determinant identity cancels the acoustic contraction of
$D(Cof F)$, including the $V_J$ part of that stress.
$V_(J J)$ remains in the longitudinal acoustic increment, and the
$V_(J phi)$ and $V_(phi phi)$ contributions have lower derivative order.
This verifies §§2–4 and equations (8)–(11).

The kernel splits between two shear axes orthogonal to $w=J F^(-top) xi$
and a scalar–longitudinal block. On a shared shear sheet the latter block
has rank one under $alpha>0$ and gives a genuine third amplitude. For
general states its rank and the gap determine whether the two reduced
mode labels can be followed separately. In the first-order system the
eight-dimensional physical amplitude space has all gradient amplitudes
proportional to $xi$ in their material derivative index. The positive time
matrix restricts to an inner product there. The symbol is self-adjoint
for that inner product. A zero frequency would force zero velocity and
then zero gradient amplitude by positive acoustic stiffness. Turning the
time–space mixing continuously to zero preserves that exclusion and hence
the four positive and four negative signed frequencies counted with
multiplicity. On an open near-matched domain, the reduced signed roots
continue from distinct scalar and longitudinal roots on each sheet.
A mixed time–space background need not give equal magnitudes on the two
sheets at fixed $xi$. This covers REQ-004.

Independent localized changes of the placement and scalar configurations
and velocities respect the spatial gradient constraints. In §6 the signed
phase chooses the leading wavefront amplitude, while the scalar channel and
the three displacement projections distinguish the four physical
preparations. In a coupled branch the two-channel amplitude ratio follows
from the reduced kernel. A pure stimulus can feed both reduced branches.
This covers REQ-005.

== Classification, controls and geometry <classification-review>

Equations (11)–(12) correctly identify the third mode condition on the
shear shell. The positive longitudinal diagonal first forces
$b(J)=c_0^2 a(J)$ on the actual zero-derivative family at each covered
$J$. At fixed $J$ with this ratio the reduced determinant is a negative
square times $|w|^2$. Admissible variations with only $theta$ or only
$G ⋅ xi$ nonzero force the corresponding derivative of the coefficient
to vanish. Conversely, constants and the matched ratio produce two shear
axes and one scalar axis on both sheets in every nonzero direction. This
uses the nonvanishing longitudinal gap and the realized near-rest interval.
The exact condition for a pointwise scalar-like match is weaker. The
constant-scalar restriction can survive when its scalar force vanishes
throughout the comparison and is left by an independently prepared scalar
perturbation. This covers REQ-006.

The two $V=0$ controls agree at quadratic order at undeformed rest.
Changing the volume with zero scalar derivatives leaves a squared speed
gap $epsilon c_0^2(J-1)$. At the finite nonzero-gradient witness, normalize
inertia and take $xi$ along that gradient. The longitudinal diagonal
increment is $g'' (frac(65,64))=frac(4096,4225)+frac(1,3)$, and the scalar increment and
coupling are each $1/2048$. The reduced stiffness minus the shear stiffness
has positive first diagonal and determinant
$frac(g'' (frac(65,64)),2048)-frac(1,2048^2)$. Both reduced squared speeds exceed the
shear value and the nonzero coupling mixes both channels. The lower
branch returns to the scalar as the gradient is reduced. Perpendicular
directions still split at $J!=1$. The minor expansion and mixed-term
bound in §7 give uniformly positive full spatial energy on the path and
an open neighborhood of it. With $V=0$, proper rotations of placement
and material axes and scalar shifts preserve the split law. Those
symmetries leave the coefficient conditions unenforced. This covers
REQ-007 and REQ-008.

The shear representative in §8 has constant coefficients in the supplied
material coordinates and thus zero Riemann curvature. The Weyl tensor
still vanishes after any smooth positive conformal rescaling, even where
Ricci curvature changes. Compatible local placement preserves these
tensorial statements as a coordinate change. The separate longitudinal
branch excludes a universal cone for the modeled signals. Physical
scale, an equivalence principle and Einstein dynamics each require
additional premises. This covers REQ-009.

== Exact replay, PDF and remaining edits <delivery-review>

I executed the candidate's #raw("verify.py") under project Python 3.12.13.
It returned exit 0, empty stderr and byte-identical JSON. I also evaluated
the finite witness inequalities with exact rational arithmetic, including
the closed path bound for the determinant Hessian coefficient. The finite
calculations check signs, determinants, kernel dimensions, potential terms
and control values on their tested inputs. The all-direction result comes
from the analytic argument. The installed delivery owner reopened the exact
candidate as a current review handoff. I inspected all seven corresponding
page images, including the mixed terms, denominators, links between
numbered sections and equations, and all bibliography entries. I observed
readable typesetting throughout. The scientific review covers REQ-010 and
the scientific content and current candidate delivery of REQ-011. The
integrated final edition, its independent reader review and its project-level
acceptance are later checkpoints.

One optional local correction concerns the path in §7 near equation (16).
Write $0 <= q+1 < 1/32$ on the path including its rest endpoint.
The latter has $q+1=0$. The proof uses the strict upper bound and remains
valid on the closed path. In §8, physical scale selection needs independent
normalization. A calibrated clock or four-volume rule supplies an example
of such normalization. These refinements leave the classified domain,
witnesses and verdict intact.

#bibliography("review-references.bib", style: "apa")
