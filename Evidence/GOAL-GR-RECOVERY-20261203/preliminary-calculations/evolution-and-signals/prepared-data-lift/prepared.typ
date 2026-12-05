#set document(title: "Evolving prepared oscillator data on an Einstein–dust solution", author: "Project Director")
#set page(paper: "us-letter", margin: (x: 0.87in, y: 0.73in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt)
#set par(leading: 0.56em)
#set heading(numbering: none)
#text(size: 21pt, weight: "bold")[Evolving prepared oscillator data on an Einstein–dust solution]
#parbreak()
#text(size: 10pt)[GR recovery programme · Preliminary correspondence result for independent review]

The incremental affine theory places a spatial constraint on its clock data. Once that constraint holds on a Cauchy slice, it propagates by the original oscillator dynamics. An explicit formula lifts a whole smooth single-stream development on the regular branch. The construction uses canonical oscillator coordinates throughout, including at zero amplitude.

= An initial-data test and its propagation
Let $(g,u,rho,F,phi)$ solve the declared neutral Einstein–Maxwell–scalar–dust system on a smoothly foliated, positive-density domain. The future unit dust velocity is geodesic. Work before stream crossing and loss of the regular zero-field-connected affine inverse. The gauge potential for $F$ must exist on the selected patch. Let $Sigma$ be an initial spacelike slice and put $B=ell|_Sigma$, where $ell=u^♭$. Choose actual initial real source data $theta_0,q_0,p_0$ on the slice and specify positive $m,omega$. With $mu=m+(p_0^2+omega^2q_0^2)/2$, the current equation on the slice is exactly
$ dif_Sigma theta_0+p_0 dif_Sigma q_0=-mu B. $
These derivatives are ordinary spatial pullbacks. The condition both tests a given preparation on a fixed target and determines the dust spatial covector for initial source labels. For the latter route $W=sqrt(1+h^(i j)B_i B_j)$ and the physical spatial velocity is $v^i=frac(h^(i j)B_j,W)$ in a unit-lapse, zero-shift frame. Choose number density $n>0$ and rest energy density $rho=mu n$. The usual Einstein and Maxwell constraints must hold for the resulting data.

Transport initial labels along particle worldlines and use their proper time $tau$ starting from the slice. Geodesic motion and normalization give $cal(L)_u ell=0$, so $ell=-dif tau+B$ in the material coordinates. Put $c=cos(omega tau)$, $s=sin(omega tau)$ and
$ q=q_0 c+p_0 s/omega, quad p=p_0 c-omega q_0 s, $
$ theta=theta_0+m tau-frac(p q-p_0 q_0,2). $
Rotation preserves $p^2+omega^2q^2$. It also preserves the spatial area one-form $p dif q-q dif p$ evaluated on transported label directions. Its proper-time component is $p^2+omega^2q^2$. Substitution gives the full identity
$ dif theta+p dif q=mu dif tau+dif_Sigma theta_0+p_0 dif_Sigma q_0=-mu ell. $
Thus the spatial current equation persists, $u(q)=p$, $u(p)=-omega^2q$ and $u(theta)=mu-p^2$. No phase origin or division by amplitude has been used.

#pagebreak()
= Consequences for existence and uniqueness
Set $J=sqrt(-det g)(rho/mu)u$. Conservation of target dust rest mass and transport of $mu$ give the source number equation. Set $Gamma=op("LC")(g)$ and recover the curvature input from the trace-reversed Einstein equation,
$ cal(K)=frac(op("Ric"),kappa)-dif phi ⊗ dif phi
  =rho lr((g/2+ell ⊗ ell))+lambda T^M. $
The regular incremental Legendre equations supply the remaining source variations. Conversely the same regular variation gives these target equations and the initial spatial contact test. The normal component of $J$ is fixed by the stated density and initial velocity. The initial jets of the affine connection must be those of the chosen metric development.

For fixed initial labels and chosen metric and electromagnetic gauges, a unique regular target development gives unique transported $theta,q,p,J$. Smooth controlled Einstein–Maxwell dust development with a constant scalar follows on the data class of Choquet-Bruhat and Friedrich’s Theorem 3.1 and Corollary 3.2 at zero charge. Smooth prepared labels meet the derivative needed in the initial spatial test. The companion first-order analytic construction permits a dynamical scalar. These results give source evolution for compatible preparations. They leave the topology of arbitrary target lifts, a sharp source-data Sobolev threshold and a general varying-scalar energy estimate open. #link("https://arxiv.org/pdf/gr-qc/0605096")[Choquet-Bruhat and Friedrich, §3.]

= A rotating patch that contains a resting oscillator
The initial-data test still applies at a worldline with $q_0=p_0=0$. Consider the earlier smooth constrained torus data with spatial form $B=w(x)dif y$, $w(0)=0$ and $w' lr((0))=-8/191$. On a small coordinate patch set $q_0=y$, $theta_0=0$ and define
$ A=m+omega^2 y^2/2, quad p_0=frac(-2w A,1+sqrt(1-2w^2 A)). $
The radicand stays positive on a sufficiently small neighborhood of the origin. The smooth root solves $p_0=-w(A+p_0^2/2)=-mu w$. Hence the spatial contact equation holds exactly. At the origin the oscillator is at rest, yet the spatial vorticity is nonzero. Along that worldline the particle has rest mass $m$ and its oscillator supplies no phase readings. Nearby running oscillators can still provide calibrated phases. If the clock preparation requires every oscillator to tick, the example characterizes the boundary of that preparation. The dynamics of the canonical fields stay regular there.

At positive action one can switch to a phase description and test prescribed action by $dif I∧dif B=0$ locally where $dif I!=0$. The canonical initial-data condition above also works through zeros of the oscillator. It concerns actual source labels and does not assert that an arbitrary velocity on a closed space admits globally single-valued labels.
