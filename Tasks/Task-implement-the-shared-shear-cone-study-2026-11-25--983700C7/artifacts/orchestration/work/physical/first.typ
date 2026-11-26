#set document(title: "What do the two shear preparations measure?", author: "Æther-Flow research project")
#set page(paper: "us-letter", margin: (x: 0.85in, top: 0.7in, bottom: 0.72in), numbering: "1")
#set text(size: 10.5pt, lang: "en")
#set par(justify: false, leading: 0.56em)
#set heading(numbering: "1.")
#show math.equation: set block(above: 0.65em, below: 0.65em)

#text(size: 18pt, weight: "bold")[What do the two shear preparations measure?]\
#text(size: 10pt)[Independent physical assessment of the shared shear cone · source-only first return]

= One loaded specimen, two measurements <loaded>
Two small displacement pulses can cross the same material point with the same front speed while producing different oriented displacement signals. This is an exact statement of the linearized additive elastic law on the admitted homogeneous backgrounds. A rest-matched change of law can give those signals different speeds. To attribute the difference to the law, the preparation must hold the deformation fixed and supply the reaction forces required for each solid.

Let $x=chi(t,X)$, $F=D_X chi$, $J=det F>0$, $C=F^T F$, $B=F F^T$, and $E=(C-I)/2$. Both trials use the same event $(t,X)$, the same increasing material clock $t$, the same reference and placement Euclidean rulers, and one three-component placement field. The Æther-Flow source provides a smooth four-dimensional arena and an unresolved order. The clock, rulers, material dynamics and readouts below are additional assumptions. GR supplies a separate geometric comparison.

Use energy per reference volume, mass density $rho_0>0$, and positive bulk and shear moduli $K,mu$. Put $ell=K-2mu/3$ and $b=K+mu/3$. The old law and additive law are
$ W_o = ell (tr E)^2 /2 + mu tr(E^2), quad
  W_a= mu (tr C-3)/2 + g(J), $
$ g(J)= -mu ln J + ell (J-1)^2 /2 . $
The first term in $W_a$ uses the unscaled trace of $C$. The volume-normalized trace $J^(-2/3) tr C$ defines a different material away from rest. The two models here have inertial energy $rho_0 abs(partial_t chi)^2/2$, with no dissipative stress. $K$, $mu$, both $W$'s and all stresses have pressure units.

For $S_c=ell (tr E)I+2mu E$ and $"cof" F=J F^(-T)$, differentiating the two energies gives
$ P_o=F S_c, quad P_a=mu F + g'(J) "cof" F . $
Thus $chi=F_0 X$ for constant $F_0$ and positive determinant gives constant $P$ and zero bulk acceleration in either solid. Affine boundary displacement can hold the static specimen. Its support supplies the nominal traction $P N$ per reference area for each reference outward normal $N$. Equivalently, the Cauchy stress is $sigma=P F_0^T/J$ and Nanson's area relation gives the same force. Matching $F_0$ generally requires different support forces. For $F_0="diag"(lambda,1,1)$, the second-face nominal traction is in the $e_2$ direction with coefficients $ell (lambda^2-1)/2$ for the old law and $mu + lambda g'(lambda)$ for the additive law.

At rest $g(1)=0$, $g'(1)=-mu$, $g''(1)=b$, and $P_o=P_a=0$. For any gradient increment $H$, write $D=(H+H^T)/2$ and $"dev" D=D-(tr D)I/3$. The determinant contributes $D J[H]=tr H$ and $D^2 J[H,H]=(tr H)^2-tr(H^2)$ at $I$. Combining these with the trace term gives the common full rest Hessian
$ D^2 W(I)[H,H]=K(tr D)^2+2mu norm("dev" D)^2 . $
This tests rotations, dilations and their combinations with shear and fixes the quadratic energy at one half this expression. The common kinetic density fixes the inertia independently.

#pagebreak()
= Choose a front and resolve its polarization <readouts>
For a material covector $xi != 0$, a local plane disturbance has increment $p ⊗ xi$ times a scalar profile derivative. $p$ lies in placement space. Multilinearity of the determinant gives $det(F+s p ⊗ xi)=J (1+s p dot F^(-T)xi)$, since any term containing the new column direction twice vanishes. Define $u=F^(-T) xi$. With $|p|$ denoting the Euclidean norm, the acoustic form is $p dot Q_R (xi)p=D^2W(F)[p ⊗ xi,p ⊗ xi]$. The additive stretch energy contributes $mu abs(xi)^2 abs(p)^2$; the volume energy contributes $g''(J) J^2 (p dot u)^2$. Polarizing yields
$ Q_(R,a)(xi)=mu abs(xi)^2 I + J^2g''(J) u u^T . $
For the old law, differentiating $F S_c$ and multiplying its increment by $xi$ yields
$ Q_(R,o)(xi)=(xi dot S_c xi)I + mu abs(xi)^2 B + b (F xi)(F xi)^T . $
The first term comes from perturbing the placement factor in the nominal stress. The highest eigenvalue is the branch continuously connected to compression in the admitted neighborhood. The lower pair are the two shear-connected branches. Their polarizations follow the eigenspaces of this complete symmetric matrix. Away from an axis, the old shear-connected displacement can acquire a volume signal. No fixed principal-axis test classifies all old-law normals.

On a static homogeneous placement let $k=F^(-T)xi$ and take its direction $n=k/abs(k)$. Stiffness and inertia per current volume are $Q_E (k)=frac(Q_R (F^T k), J)$ and $rho_c=rho_0/J$. For the additive solid,
$ Q_E (n)=frac(mu (n dot B n),J) I + J g''(J) n n^T, $
$ c_T^2=frac(mu (n dot B n),rho_0), quad
  c_L^2=c_T^2+frac(J^2 g''(J),rho_0) . $
The corresponding material characteristic determinant for frequency $Omega$ is
$ (mu abs(xi)^2-rho_0 Omega^2)^2
  (mu abs(xi)^2 + J^2g''(J)abs(u)^2-rho_0 Omega^2). $
At rest the squared speeds differ by $b/rho_0$. Positive $g''$ keeps the longitudinal speed separate.

Fix orthonormal $p_1,p_2$ spanning $n^perp$. The transverse projector $Pi=I-n n^T$ has rank two and $Q_E (n)Pi=rho_c c_T^2 Pi$. Each prepared displacement $epsilon p_i f(xi dot X - Omega t)$ is compatible because its gradient is the gradient of a placement perturbation. Choose a smooth profile with nonzero slope at the sampled point. Supply its corresponding velocity to excite a single traveling sign. A cutoff equal to one on the relevant domain of dependence localizes the initial preparations; the cutoff edge has no effect there during the readout. Both preparations have positive inertial coefficient. Two oriented displacement pickups distinguish them even when their front arrival times agree. Their linear material volume readout has coefficient $J p_i dot u=0$; a longitudinal preparation with $p=u/abs(u)$ has coefficient $J abs(u)>0$. One volume pickup alone cannot distinguish the two transverse preparations, and derivatives at profile nodes would give a spurious null reading.

#pagebreak()
= Where an experiment is admissible <domain>
Here is a common, checkable open domain in all nine entries of $F$. It also supplies time-dependent solutions for the compatible data just described. Choose the nontrivial volume perturbation $g_1(J)=g(J)+mu(J-1)^4$. For each of $W_o,W_a,W_1$ form $A_W (F)=D^2(W+mu J)(F)$ as a symmetric $9 times 9$ matrix in the Cartesian gradient basis. Adding $mu J$ supplies a positive control on infinitesimal skew gradients. At $I$, writing $R=(H-H^T)/2$ gives in all three cases
$ H dot A_W (I) H =mu norm("dev" D)^2+(K+2mu/3)(tr D)^2+mu norm(R)^2
  >= mu norm(H)^2 . $
Here the dots denote the full matrix-space inner product. A sufficient set consists of all $F$ with positive determinant, $g''(J)>0$, $norm(F-I)<1/4$, and
$ max_W norm(A_W (F)-A_W (I))_"Frobenius" < delta,
    quad delta = min(mu/2,b/4). $
All inequalities are strict and hold at $I$. This set therefore contains simple shear, independent principal stretches and arbitrary sufficiently small perturbations of every matrix entry. For a different finite value of the volume parameter the same construction includes its own adjusted Hessian. A convex mixture of the two original laws obeys the same bound.

The Frobenius bound also bounds operator norm. For every unit material normal and polarization, the rank-one second derivative of $J$ vanishes, so the acoustic matrix differs from its rest matrix in operator norm by less than $delta$. The min–max principle bounds every eigenvalue from below by $mu-delta$ and the gap between the upper and the second branch from below by $b-2delta$. These are positive for every specified $K,mu$. The inequalities in this paragraph are lower bounds on *stiffness*. Division by $rho_0$ gives the corresponding squared-speed bounds.

For the local evolution, extend a homogeneous background into reference space and consider smooth compactly supported displacement and velocity increments in its interior. Write the first-order equations as $partial_t F = D_X v$, $rho_0 partial_t v = "Div"_X P$. The bulk stress may be augmented by $mu "cof" F$ on compatible gradients, since mixed derivatives commute and $"Div"_X ("cof" D_X chi)=0$. This device is used only for the evolution estimate. The original $P N$ is the actual loading. Contract the first equation with $A_W$ and use the augmented stress in the second. The two spatial off-diagonal blocks for each reference derivative are transposes by Hessian symmetry. The time coefficient is $"diag"(A_W,rho_0 I)>0$ uniformly on a sufficiently small closed ball about the chosen background. The coefficients there are smooth since $J>0$. These facts give the symmetric-hyperbolic local Cauchy problem for smooth initial data. The initial $F$ is the gradient of the prescribed initial placement, and integrating $partial_t F=D_X v$ preserves this condition. Continuity keeps $F$ in the selected ball and $J$ positive for some short time. The usual Cauchy result and its domain of dependence apply to this interior extension. See @Geroch1996, Appendix B, and the elastodynamic whole-space formulation in @Hughes1977, §4.

Stay within that existence interval; for a readout a reference distance $d$ from a changed boundary, also take $t<d/V$ with $V$ a uniform upper characteristic-speed bound for the chosen compact state ball. This excludes reflected or incoming boundary data and places no demand on the subsequent finite-body motion. A smooth compatible time-dependent background used in a propagation claim must itself satisfy momentum balance with its specified forces and support.

#pagebreak()
= Two changes of law and an oblique readout <controls>
At $F="diag"(lambda,1,1)$, $xi=e_2$, and $J=lambda$, both full matrices are diagonal in the same Cartesian basis. Write $d=lambda^2-1$. The nominal stiffnesses on $e_1,e_3$ are respectively $mu lambda^2+ell d/2$ and $mu+ell d/2$ in the old solid; both are $mu$ in the additive solid. The third polarization is along $e_2$. Consequently for the specified convex energy mixture the transverse *squared* speeds differ by
$ c_(e_1,eta)^2 - c_(e_3,eta)^2=eta mu (lambda^2-1)/rho_0 . $
Linearity here uses common eigenvectors. Arbitrarily small positive admixtures split the pair in this direction at each small nonzero axial strain. Extension puts the axial displacement first in speed; compression reverses the ordering. At $eta=0$ they agree, and at $eta=1$ one recovers the old-law control. The two endpoint Hessians and inertia agree at rest, so the entire mixture passes the resting calibration.

Within the additive family, adding $zeta mu (J-1)^4$ contributes zero to the first two derivatives at rest. At fixed $F$, the additional acoustic term is $12 zeta mu J^2 (J-1)^2 u u^T$ per reference volume. The full transverse plane and normal speed persist at every admitted direction. At $J != 1$ and $zeta>0$, the squared longitudinal speed increases by $12 zeta mu J^2(J-1)^2/rho_0$. The supporting traction must be recomputed if the volume stress changes. A change of *state* can produce directional transverse speeds without splitting the two additive shear polarizations.

For an independent exact witness, set the numerical moduli and reference density equal to one in consistent units. Take $F=I+s e_1 ⊗ e_2$, $s=1/100$, and current unit normal $n=(3/5,4/5,0)$. Put $p_1=(-4/5,3/5,0)$ and $p_2=e_3$. Here $J=1$, $xi=F^T n$, and the relative shear speed satisfies
$ c_T^2=abs(xi)^2=1+24s/25+9s^2/25=252409/250000 . $
The three volume coefficients for $p_1,p_2,n$ are $0,0,1$. The shear dispersion in a homogeneous stationary placement gives group velocity $c_0 B n/sqrt(n dot B n)$, where $c_0^2=mu/rho_0$. Its transverse projection along $p_1$ is nonzero because $p_1 dot B n=-(7s+12s^2)/25=-89/31250$. An arrival-normal measurement therefore has a different direction from the shear ray in this example.

The accompanying rational calculation checks all 81 entries of the rest Hessian, both load reactions at $lambda=99/100,101/100$, both mixture endpoints and $eta=1/1000$, the perturbed volume speeds, and the oblique projector and readouts. Over the four selected states and three endpoint materials, the largest squared Frobenius change in @domain was $28937041/3600000000 < 1/9=delta^2$. At $lambda=101/100$, $zeta=1$, the longitudinal squared-speed increase was $30603/25000000$. Outside this domain an adverse case is $K=mu/6$, $F="diag"(2,1,1)$ and $xi=e_2$. Then $J=2$, $g''(2)=-mu/4$, and the additive longitudinal material stiffness vanishes. Every logarithmic derivative in the finite controls was evaluated from its analytic expression. These finite controls complement the general matrix argument.

#pagebreak()
= Which geometry could these signals establish? <geometry>
The additive shear factor in material coordinates gives the constant-speed covector relation $-Omega^2+c_0^2 abs(xi)^2=0$. One covariant representative is $h=-c_0^2 dif t^2+dif X dot dif X$. For a smooth compatible placement and positive $J$, the same event is labelled by $x=chi(t,X)$. Write $v=partial_t chi$. A wave covector $-omega dif t+k dot dif x$ then becomes $-(omega-v dot k)dif t+(F^T k) dot dif X$. Hence the laboratory relation and representative are
$ -(omega-v dot k)^2+c_0^2 k dot B k = 0, $
$ h=-c_0^2 dif t^2 + (dif x-v dif t)^T B^(-1)(dif x-v dif t) . $
The inverse placement pulls the flat material metric into these coordinates. Its Riemann tensor vanishes throughout the chart even when $F$ and $v$ vary. Laboratory rulers can still detect different normal speeds with different directions. The coordinate identity requires local invertibility and compatibility. A physical application additionally needs the background solutions and constitutive assumptions in @domain. A general positive matrix field written in place of $B$ need not come from a compatible placement.

In four dimensions a Lorentz null cone and a choice of signature specify a conformal metric class. If an independently calibrated, positive spacetime density is $nu$, a member $h'=f^2 h$ has that density for $f=(nu/"vol"_h)^(1/4)$. Both densities must be evaluated in the same oriented local coordinates. A material Jacobian compares *spatial* volume elements. Assigning a time coordinate and measuring $J$ alone provides no independent operational calibration of spacetime four-volume.

A varying scalar can change Riemann curvature. For instance, put $tau=c_0t$, choose $f=exp(b_0 X^1)$ with inverse length $b_0 != 0$, and use the usual convention $R(f^2 h)=-6f^(-3) □_h f$ for flat $h$ in four dimensions. The scalar curvature is $-6 b_0^2 f^(-2)$. The Weyl tensor still vanishes because $h$ is flat and vanishing Weyl curvature is conformally invariant. Thus the entire class misses a GR target region whose Weyl tensor is nonzero. This is a restriction on the stated constant-parameter, Euclidean-reference construction and scalar normalization.

The two pickups excite independent directions *within one displacement field*. The longitudinal branch already has another cone. A deeper source account would need to enforce an acoustic operator acting as a scalar on the complete transverse plane under admissible changes of state and law. What source principle could also produce that same cone for a separately prepared field with its own state, dynamics and readout? To reach a target with nonzero Weyl curvature, such a principle would need dynamical degrees of freedom that change the conformal class itself, along with evidence that their backgrounds and coupling admit the proposed signals. The present experiment supplies a controlled constitutive example and a local geometric limit.

#bibliography("references.bib", style: "apa", title: [Sources for the evolution argument])
