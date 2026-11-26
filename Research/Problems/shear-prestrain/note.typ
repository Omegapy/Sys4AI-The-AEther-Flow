#set document(title: "Do two shear waves keep the same speed under strain?", author: (), date: none)
#set page(paper: "us-letter", margin: (x: 0.86in, top: 0.75in, bottom: 0.74in), numbering: "1")
#set text(font: "Libertinus Serif", size: 10.6pt, lang: "en")
#set par(leading: 0.58em, spacing: 0.55em)
#set heading(numbering: none)
#show heading.where(level: 1): set text(size: 15.8pt, weight: "semibold")
#show heading.where(level: 2): set text(size: 12pt, weight: "semibold")
#show math.equation.where(block: true): set block(above: 0.42em, below: 0.42em)
#let tr = math.op("tr")
#let dev = math.op("dev")
#let sym = math.op("sym")
#let cof = math.op("cof")
#let Div = math.op("Div")
#let diag = math.op("diag")

#text(size: 9.5pt, fill: rgb("#40505a"))[Æther-Flow research note · 25 November 2026]
#v(0.12em)
#text(size: 23pt, weight: "bold")[Do two shear waves keep the same speed under strain?]
#v(0.1em)
#text(size: 13.1pt)[Wavefronts in one elastic material under homogeneous uniaxial prestrain]

In its relaxed shape an isotropic elastic body supports two shear polarizations at the same speed. We stretch or compress the body slightly, let it stand still, and keep its elastic law and material clock fixed. The stretch axis and a nonaxial wave normal define a plane. In extension the shear polarized in that plane is faster than the shear polarized across it. In compression it is slower there. The two speeds still agree along the axis in both senses. The out-of-plane shear retains a quadratic wave cone, while the other two sheets belong to an irreducible quartic. These are statements about infinitesimal disturbances on the same loaded body.

= The loaded body and its three displacement equations <source>

Both probes use the same event $(t,X)$, where $X$ labels a material element and increasing $t$ fixes the future. Reference and placement spaces are oriented and Euclidean. With $F = nabla_X y$, $J = det F > 0$ and $E = (F^T F-I)/2$, the energy and kinetic density per unit reference volume are
$ W = 1/2 K (tr E)^2 + mu norm(dev E)^2, quad 1/2 rho abs(partial_t y)^2. $
The bulk modulus $K$, shear modulus $mu$ and reference density $rho$ are arbitrary positive constants. Write $ell=K-2mu/3$, $a=K+mu/3$, and $L=a+mu$. The moduli have stress units. A modulus divided by $rho$ has units of squared speed.

Set $F_0=diag(lambda,1,1)$, $d=lambda^2-1$ and vary only $lambda>0$. The affine placement $y_0=F_0 X$ has $v_0=0$, $J_0=lambda$ and compatible gradient. Its second and first Piola stresses are
$ S_0=d/2 diag(L,ell,ell), quad P_0=F_0 S_0=d/2 diag(lambda L,ell,ell). $
All components are constant, hence $Div_X P_0=0$. An affine boundary displacement holds the two lateral stretches at one. A face with reference normal $N$ carries reaction $P_0 N$, including a lateral normal stress $ell d/2$ when it is nonzero. We study the interior before reflected disturbances arrive.

Put $y=F_0 X+epsilon w$, $H=nabla_X w$. In $P=F S$ with $S=ell (tr E) I+2mu E$, the terms linear in amplitude are
$ delta P = H S_0 + F_0 [ell tr (F_0^T H) I + mu (F_0^T H+H^T F_0)]. $
Keeping order $epsilon$ in $rho y_(t t)=Div_X P$ discards $O(epsilon^2)$ and higher orders. No expansion in $d$ enters the resulting symbol. For a wave with phase $k dot X-omega t$ and polarization $p$, all three displacement components obey $Q(k)p=rho omega^2 p$, with
$ Q(k)=(k^T S_0 k) I+mu abs(k)^2 F_0 F_0^T+a (F_0 k)(F_0 k)^T. $

#pagebreak()
= A strain interval in which the waves exist <validity>

For $C_* = max(3K,2mu)$, $M=L/2+3C_*$ and $m=min(mu,a)$, choose
$ d_* = min(1/2,m/(4M)), quad sqrt(1-d_*) < lambda < sqrt(1+d_*). $
This sufficient open interval exists for any fixed positive moduli. At rest the symbol for unit $n$ is $mu I+a n n^T$, with shear eigenvalue $mu$ twice and compression eigenvalue $L$.

To bound the change, put $U_F=sym (F^T H)$ and $C U=ell(tr U)I+2mu U$ on symmetric matrices. Its norm is $C_*$. The energy Hessian on $H$ is $S colon (H^T H)+U_F colon C U_F$, where the colon contracts both indices. At $F_0$ the stress norm is at most $L abs(d)/2$, while $norm(U_(F_0)-U_I) <= abs(d) norm(H)$ and $norm(U_(F_0))+norm(U_I) <= 3 norm(H)$. The Hessian changes by at most $M abs(d) norm(H)^2$. Choosing $H=p ⊗ n$ here and below means the rank-one map $H_(i A)=p_i n_A$. The change in each unit-normal acoustic eigenvalue is smaller than $m/4$. Thus $Q(k) >= (3mu/4) abs(k)^2 I$, and the largest eigenvalue stays more than $a abs(k)^2 /2$ above the shear pair.

For compatible linear data the Fourier oscillators conserve $rho abs(partial_t hat(w))^2 + hat(w)^* Q(k) hat(w)$. This controls velocity and displacement gradient. Uniform translation at $k=0$ solves $w_(t t)=0$. Compact interior data can be observed for a time smaller than their reference distance to a support divided by $sqrt((L+m/4)/rho)$.

A short nonlinear evolution also realizes these backgrounds. Add $mu tr (cof F)$ to the energy for the interior equations. Its stress has zero divergence on gradients and its Hessian vanishes on rank-one increments. At rest the augmented Hessian is $mu norm(H)^2+a(tr H)^2$ on *all* matrices. The same bound gives a positive Hessian in a neighborhood of each admitted $F_0$. It symmetrizes the first-order system for $(F,v)$, with positive mass block $rho I$. The equation $F_t=nabla_X v$ propagates the gradient constraint. Smooth coefficients, $J>0$ and small compatible data $(nabla u_0,v_0) in H^s (RR^3)$, integer $s>=3$, then give local existence, uniqueness and continuous dependence by the symmetric-hyperbolic Cauchy theorem @Geroch1996. The corresponding threshold for three-dimensional elastodynamics is $s>5/2$ @Hughes1977. The lifetime is local and depends on the data.

= The three polarizations <modes>

Set $r=k_1^2$, $s=k_2^2+k_3^2$, $h=r+s>0$ and $b=mu d$. For $s>0$ let $k_perp=k-k_1 e_1$. Use the axial unit vector $e_1$, the unit radial direction $e_r=k_perp/sqrt(s)$ and $e_phi=e_1 times e_r$. In that frame the azimuthal eigenvalue is $q=mu h+d(ell h+2mu r)/2$. The in-plane block relative to $q I$ is
$ B=mat(b h+a lambda^2 r, a lambda k_1 sqrt(s); a lambda k_1 sqrt(s), a s), quad
T=tr B=b h+a(lambda^2 r+s). $
Its roots $t_±=(T±sqrt(T^2-4 a b h s))/2$ give eigenvalues $q+t_-$ (shear) and $q+t_+$ (compression). Divide each eigenvalue by $rho h$ to obtain squared phase speed. The azimuthal line starts in the shear band and stays there by continuity and the gap. The upper in-plane root therefore satisfies $t_+>0$.

#pagebreak()
= Which wave is faster, and what does it change? <directions>

The restoring force on $e_phi$ is $q$. The other shear differs by $t_-$, whose sign is the sign of $d s$, since $t_- t_+ = det B = a mu d h s$. This identity covers the sphere once the axial directions $s=0$ are included. The table names the two shear preparations relative to the plane of the stretch axis and the normal. Dilation below means first-order volume change.

#table(
  columns: (1.05fr, 1.22fr, 1.24fr, 1.23fr), inset: (x: 5pt, y: 4pt),
  align: left + horizon,
  stroke: (x: none, y: 0.33pt + luma(78%)),
  table.header([*State*], [*Wave normal*], [*Shear speeds*], [*Shear dilation*]),
  [Rest], [Every direction], [Equal], [Zero on both],
  [Either strain], [Both axial senses], [Equal], [Zero on both],
  [Extension], [Perpendicular], [In-plane faster], [Zero on both],
  [Compression], [Perpendicular], [In-plane slower], [Zero on both],
  [Extension], [Oblique], [In-plane faster], [In-plane nonzero],
  [Compression], [Oblique], [In-plane slower], [In-plane nonzero],
)

For $n=k/abs(k)$ the resting shear eigenspace is $n^perp$ and compression points along $n$. On the strained axis every basis of $e_1^perp$ gives shear and compression points along $e_1$. At a perpendicular normal the in-plane shear lies on $e_1$, compression on $e_r$, and $c_1^2-c_phi^2=mu d/rho$. Among proper rotations fixing a given oriented normal, rest allows every rotation about it. A nonrest background preserves the *line* of the strain axis. At an axial normal all rotations about that axis still act on the transverse plane and enforce equality. At a perpendicular normal only identity and the half-turn about the normal remain. At an oblique normal only identity remains. Neither smaller group enforces equality of the two shear speeds.

For oblique propagation the in-plane projectors are $Pi_±=(B-t_∓ I)/(t_±-t_∓)$. A representative eigenvector is $(B_(12),t_±-B_(11))$ in the $(e_1,e_r)$ frame. At rest their limits are respectively along and perpendicular to $n$ within that plane. Let $c=k_1/sqrt(h)$ and $s_theta=sqrt(s/h)$. The fractional volume readout of a pulse $p f(k dot X-omega t)$ is $delta J/J_0=f' sqrt(h) m_x dot p$, where $m_x=(c/lambda,s_theta,0)$. It vanishes on $e_phi$ and is nonzero on the compression direction at rest, at the axis and at the equator. For a unit in-plane mode the squared coupling is $m_x^T Pi_± m_x$. For $u_perp=(-s_theta,c/lambda)$ one finds $u_perp^T B m_x= -L d h c s_theta/lambda$. At an oblique nonrest normal both eigenmodes have nonzero dilation. A volume-free in-plane preparation excites both. An azimuthal preparation isolates a dilation-free eigenmode. At the equator one must resolve the transverse polarization to select an individual speed.

= The same wavefront in current coordinates <spatial>

The map $x=F_0 X$ sends $k$ to $kappa=F_0^(-T) k$ for *both* probes. For instance, $k=(3/5,4/5,0)$ becomes $kappa=(3/(5lambda),4/5,0)$. With $A_(i A j B)=(partial P_(i A))/(partial F_(j B))$ the pushed-forward stiffness and density are $A'_(i a j b)=lambda^(-1) (F_0)_(a A) (F_0)_(b B) A_(i A j B)$ and $rho'=rho/lambda$. Hence $Q'(kappa)=Q(k)/lambda$. The same $p$ and $omega$ solve each transformed eigenproblem. Both readouts give $delta J/J_0=f' p dot kappa$. Each current phase speed is its reference value times $5/sqrt(9/lambda^2+16)$. The common positive factor preserves the ordering. This compares normals to phase fronts. A pulse trajectory would require a group-velocity calculation.

#pagebreak()
= Which sheets are metric cones? <factors>

A metric in this question specifies the zeros of a nondegenerate Lorentzian quadratic in the entire wave covector $(omega,k)$. Directional equality alone cannot establish a common quadratic. Put $z=rho omega^2$. The determinant on physical displacements is
$ det(z I-Q(k))=(z-q) [(z-q)^2 - T (z-q)+a b h s]. $
At rest its factors are $(z-mu h)^2 (z-L h)$. The repeated shear factor carries two independent polarizations, and the compression cone is distinct. At every admitted stretch the azimuthal shear still has the quadratic
$ -rho omega^2 + (mu+L d/2) r + (mu+ell d/2) s =0. $
Both spatial coefficients are positive by the acoustic bound. The form therefore has one negative and three positive directions. Wavefronts determine its conformal cone without setting an interval scale.

For $d != 0$ let $A=a+L d$ and $B_0=a-b$, positive in the admitted interval. The in-plane discriminant is
$ T^2-4 a b h s = (A r+B_0 s)^2 + 4mu L d^2 r s. $
The coefficients of $r^2$ and $s^2$ would fix the magnitudes of the coefficients of any squared linear form at $A$ and $B_0$. Its mixed coefficient would have magnitude $2A B_0$. The actual mixed coefficient is strictly larger. A quadratic for one complete in-plane sheet can be normalized in $omega^2$, since a pure temporal covector is never characteristic. The two opposite frequencies on that sheet force time-space cross terms to vanish. Axial rotation invariance leaves only $r$ and $s$ as spatial terms. This would require the square discriminant just excluded.

Tilted factors cannot pair opposite-frequency pieces of *different* sheets either. The homogeneous quartic, monic in $omega$ after rescaling, has no purely spatial factor. Any real homogeneous linear factor would give zero frequency at a nonzero spatial covector, violating positivity. In a factorization into two monic quadratics, connected axial rotations fix each factor. Each must then have form $omega^2+beta k_1 omega+C(r,s)$ with $C$ linear. The vanishing odd powers of $omega$ force opposite tilt coefficients and either zero tilt or identical $C$'s. Identical $C$'s would give a square at $k_1=0$, although the two in-plane eigenvalues there are distinct. Zero tilt again requires a square discriminant. This excludes real polynomial factorization for nonzero strain throughout the interval, including $ell=0$.

= What this requires of a successor <conclusion>

The model grants material time and Euclidean reference and placement spaces. A single displacement field produces all three branches. Rest-state agreement of its shear polarizations fails on arbitrarily close supported backgrounds, even while the local evolution stays well posed. The result constrains the signals in this material and remains compatible with an independently supplied spacetime geometry. The general-relativistic benchmark supplies no elastic law here.

A future source model seeking common propagation must motivate a shared Lorentzian factor for independent modes throughout an open set of admitted states. Its metric could change with the state. A symmetry or constraint restricting the backgrounds must itself be preserved by the dynamics and allow the perturbations used as probes. Independent matter coupling and clock calibration remain open.

The nominal-stress companion checks 63 rational cases by differentiating the cubic stress exactly. They include both strain signs, axial and oblique directions, and examples with $ell<0$, $ell=0$ and $ell>0$. The identities and estimates in the argument establish its all-direction scope.

#bibliography("references.bib", style: "apa", title: [References])
