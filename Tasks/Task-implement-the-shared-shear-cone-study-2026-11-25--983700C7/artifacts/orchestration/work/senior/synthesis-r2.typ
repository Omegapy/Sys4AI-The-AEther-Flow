#set document(title: "Two independent calculations of the shared shear cone")
#set page(paper: "us-letter", margin: (x: 0.86in, top: 0.72in, bottom: 0.75in), numbering: "1", number-align: right)
#set text(font: "Libertinus Serif", size: 11.3pt, lang: "en")
#set par(leading: 0.60em, justify: false)
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 16pt)
#show heading.where(level: 2): set text(size: 12.5pt)
#show math.equation: set text(font: "New Computer Modern Math")
#let tr = math.op("tr")
#let dev = math.op("dev")
#let sym = math.op("sym")
#let diag = math.op("diag")
#let cof = math.op("cof")

#text(size: 11.4pt, style: "italic")[Æther-Flow research review · Science round 1]
#v(0.2em)
#text(size: 22pt, weight: "bold")[Two independent calculations of the shared shear cone]
#v(0.25em)
#text(size: 13pt)[Scientific synthesis and technical-fidelity disposition · Revision 2]

A material with two independent transverse displacement preparations need not propagate them at different speeds. It can give every vector in their polarization plane exactly the same stiffness, for every propagation direction, after a finite background deformation. This review locates that property in one additive elastic energy. It also identifies what the resulting wavefronts could tell an observer about geometry. The result is conditional on one field, a supplied clock and a local physically supported state.

= How the two tensor calculations meet

Use the common time $t$ and a compatible placement $x=chi(t,X)$ from Euclidean material coordinates into Euclidean placement space. Set $F=D_X chi$, $J=det F>0$, $B=F F^top$, $E=(F^top F-I)/2$, $ell=K-2mu/3$ and $a=K+mu/3$ for positive constants $K,mu,rho_0$. The stored energies per reference volume are
$ W_o=mu norm(E)^2+ell (tr E)^2/2, quad W_a=mu (tr(F^top F)-3)/2+g(J), $
where $g(J)=-mu log J+ell(J-1)^2/2$. The two laws have the same positive kinetic coefficient $rho_0$. The trace here is the unnormalized stretch invariant. With $C=J F^(-top)$ and $S=ell(tr E)I+2mu E$, their nominal stresses are $P_o=F S$ and $P_a=mu F+g'(J)C$. The identities $g'(1)=-mu$ and $g''(1)=a$ match the two zero stresses and the full resting Hessian. Half its quadratic form on any $H$ is $K(tr H)^2/2+mu norm(dev sym H)^2$. A common affine displacement is a static interior solution of each law. The boundary reactions $P N$ can differ.

The incremental traction on a material wave covector $xi!=0$ is $D P[p ⊗ xi]xi$, acting on a placement displacement $p$. Put $u=F^(-top)xi$ and $w=F xi$. In the old law $D(F S)$ includes the initial stress. In the additive law $D C[p ⊗ xi]xi=0$ by cancellation between its two terms. The resulting full tensors are
$ Q_(R,o)=(xi^top S xi)I+mu |xi|^2 B+a w w^top, $
$ Q_(R,a)=mu |xi|^2 I+J^2 g''(J)u u^top. $
A separate calculation starts from the curvature of the stored energy. Along $F+s p ⊗ xi$ the determinant equals $J(1+s p⋅u)$ exactly, so the term proportional to its second derivative vanishes. The strain has a quadratic term $s^2|p|^2 xi xi^top/2$ which retains the old prestress. Polarization of each quadratic form in $p$ reconstructs cross entries as well as diagonal stiffnesses. Both calculations therefore give the same tensors.

#pagebreak()
= What constitutes a realizable wave comparison?

The current covector $k$ corresponds to $xi=F^top k$. The current stiffness is $Q_E (k)=frac(1,J) Q_R (F^top k)$ and the current mass density is $rho_c=rho_0/J$. With a current unit normal $n$, $u=n$, $P_T=I-n n^top$, and
$ Q_E P_T=rho_c c_T^2 P_T, quad c_T^2=frac(mu n^top B n,rho_0), quad
   c_L^2=c_T^2+frac(J^2 g''(J),rho_0) . $
The material shear stiffness $mu|xi|^2$ has multiplicity two on $u^perp$ and a distinct compression stiffness on its normal. The old material instead has three ordered eigenvalues of its full symmetric tensor. The secular polynomial of its diagonal-plus-rank-one representation remains valid when diagonal entries coincide. Two compatible oriented transverse profiles have zero linear volume signal and separately measurable displacements. Compression gives $delta J=J f'$ for unit $n$. Sample a nonzero slope to distinguish dilation. The static shear group velocity points along $B k$ and can be oblique to the front normal.

Fixed affine shapes must admit stable interior waves for the comparison to have physical meaning. Augment the energy by $mu(J-1)$. For compatible fields its stress divergence vanishes by the Piola identity. Its rank-one stiffness vanishes by the affine determinant identity. The actual supporting traction is still computed from the original energy. The augmented resting tangent is
$ A_* H=mu H+a(tr H)I. $
Fix any finite positive quartic endpoint $zeta_*$. Take the connected component containing $I$ of the strict set with $J>0$, $g''(J)>a/2$ and the three full augmented Hessians within $delta=min(mu,a)/4$ of $A_*$ in Frobenius norm. The endpoints are the old law, additive law and additive law with $zeta_* mu(J-1)^4$ added. Continuity supplies a ball, and convexity of the norm bounds the two interpolations. On unit material normals the stiffnesses exceed or equal $mu-delta>0$. The top branch stays at least $a-2delta>0$ above the next by the minimum–maximum principle. The energy derivation uses a row-sum bound and the sufficient regularity condition $m>=4$.

The symmetric velocity–gradient system has positive time blocks $rho_0 I$ and $A(F)$. Compatible small compact perturbations of the homogeneous gradient in $H^m(RR^3)$, integer $m>=3$, admit unique local evolution by the symmetric-hyperbolic Cauchy theorem. Integration of $partial_t F=D_X v$ preserves the gradient constraint. Time continuity preserves $J>0$ locally. Use the interior before a signal arrives from the boundary or cutoff. These assumptions distinguish the linear wave experiment from unrestricted nonlinear evolution.

= Two ways to change the material

For $W_eta=(1-eta)W_a+eta W_o$ take $F=diag(s,1,1)$ and $xi=e_2$. Both tensors have eigenvectors $e_1,e_3$. Their signed difference of squared speeds is $eta mu(s^2-1)/rho_0$, positive in extension and negative in compression for every $eta>0$. This holds up to both endpoints. With the alternative $g_zeta=g+zeta mu(J-1)^4$, only the longitudinal squared speed changes at fixed $F$, by $12zeta mu J^2(J-1)^2/rho_0$. The entire transverse projector and common speed survive. Exact rational substitutions test both controls. The constitutive identities prove the directional and parameter claims.

#pagebreak()
= Which geometry can those wavefronts determine?

Put $c_0^2=mu/rho_0$. A representative of the double material shear cone is $h=-c_0^2 dif t^2+dif X^top dif X$. With $v=partial_t chi$, the inverse placement gives $dif X=F^(-1)(dif x-v dif t)$. Equating the material and current phase one-forms gives $xi=F^top k$ and $omega_R=omega-v⋅k$. In current coordinates,
$ -(omega-v⋅k)^2+c_0^2 k^top B k=0, $
$ h=-c_0^2 dif t^2+(dif x-v dif t)^top B^(-1)(dif x-v dif t). $
A translating supported equilibrium realizes the convective term. More general smooth coordinate changes preserve intrinsic curvature, and any claimed wave background must additionally solve the balance in the admitted regime. The displayed metric is a pullback of a constant metric. Consequently its Riemann tensor vanishes in either chart despite directional speeds measured by placement rulers.

At a single material event, comparison of a second quadratic form on $(1,n)$ and $(1,-n)$ for every unit $n$ forces its time–space components to vanish in an orthonormal frame of $h$. Its spatial form must be constant on the unit sphere. The common cone therefore fixes $Omega^2 h$ with $Omega>0$ for the chosen signature. A calibrated positive four-volume density would select $Omega$ by a fourth root. A varying scale can curve the metric. For $T=c_0t>0$ and $Omega=L/T$, $R=-6Omega^(-3) □_h Omega=12/L^2$ in the article’s convention. The one-up Weyl tensor remains zero under every smooth positive rescaling. A target with nonzero Weyl tensor on the matched patch cannot lie in this conformal class.

A source account would have to explain the scalar action on the whole transverse plane. An independent second field needs its own state, preparation, readout and derived propagation law on the same events. Inserting the shared metric into that law would assume the common coupling. Reaching nonzero Weyl curvature also requires a dynamical change of conformal class with admissible initial data.

= What the independent reader could verify

The reader recovered the tensor mechanism, stability and both controls, the moving spacetime map and the conformal restriction from the eight-page edition. Six independent-script replays in this review covered the original two programs, the two specialist comparisons, and the targeted and full-Hessian cross-comparisons. Complete matrices agreed. The signed low-admixture control reproduced $513/67108864$ and $-511/67108864$. This is analytical and computational continuum research. Formal kernel checking and a physical measurement are separate undertakings.

The public `verify.py` must contain both independently attributable routes. One differentiates nominal traction. The other expands the energy and determinant along matrix increments and polarizes the curvature to recover every matrix entry. Compare all nine entries in both frames on identical admitted inputs. Report projector, density, breaking and preservation controls, moving and adverse tests. Copy this single file into an empty directory and run `python3 -B verify.py`. Record its actual new digest and the original two program hashes. The complete portable acceptance check is in `synthesis-r2.md`.

The article keeps its two source directions on pages 3 and 7. The first reader PDF misprints the longitudinal increment on its page 2. In the dated reader account put $J^2 g''(J)$ over $rho_0$ and compare the rendered fraction to the article. Preserve the first reading. The final reader, fidelity, page and delivery checks attach to the implemented article and its actual PDF.
