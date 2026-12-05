#set document(title: "Can a rotating dust flow carry a prescribed clock energy?", author: "Project Director")
#set page(paper: "us-letter", margin: (x: 0.86in, y: 0.74in), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt)
#set par(leading: 0.58em)
#set heading(numbering: none)
#text(size: 21pt, weight: "bold")[Can a rotating dust flow carry a prescribed clock energy?]
#parbreak()
#text(size: 10pt)[Æther-Flow GR recovery programme · Preliminary correspondence test]

An Einstein dust stress specifies the density and velocity, leaving the microscopic energy of each oscillator undetermined. The affine current equation nevertheless restricts which preparations can occupy a given rotating flow. At a regular point of the prescribed action profile, the necessary condition is also sufficient locally. It gives an observable test if the oscillator amplitudes and the velocity field can be measured separately.

= A condition on measured quantities
Take the incremental positive-density branch and a single stream of geodesic dust. Assume the oscillator has positive action $I=(p^2+omega^2 q^2)/(2omega)$ on the patch, fixed positive $m,omega$, and mass $mu=m+omega I$. In local phase coordinates $q=sqrt(frac(2I,omega)) sin alpha$, $p=sqrt(2I omega) cos alpha$. The source equations give $u(I)=0$, $u(alpha)=omega$ and $dif theta+p dif q=-mu u^♭$. Set $psi=theta+I sin alpha cos alpha$. Direct differentiation gives
$ dif psi + I dif alpha = -mu u^♭, quad mu dif u^♭= -dif I ∧ (dif alpha + omega u^♭). $
Taking one more exterior product yields $dif I ∧ dif u^♭=0$. Spatially, the action gradient is perpendicular to the vorticity vector defined by the dual of the spatial velocity curl. This condition compares calibrated amplitude and the physical velocity field. The metric alone contains neither the number of oscillators nor their individual actions.

= Local sufficiency when the action gradient is nonzero
Choose material proper time $tau$ and transported spatial coordinates. The geodesic unit velocity has $u^♭=-dif tau+B$ for a time-independent spatial one-form $B$. Write $alpha=omega tau+alpha_0$, $psi=m tau+psi_0$ with time-independent labels. The remaining equation is $dif psi_0+I dif alpha_0=-mu B$.

Suppose the prescribed $I$ is positive, advected and has nonzero spatial differential. It can serve as a local coordinate. For the closed spatial two-form $Omega=-dif(mu B)$, the measured condition gives $dif I∧Omega=-mu dif I∧dif B=0$. In coordinates $(I,y,z)$ this sets $Omega_(y z)=0$, so $Omega=dif I∧ell$ for a spatial one-form $ell$. Closure of $Omega$ makes the restriction of $ell$ closed on each surface of fixed $I$. On a small product patch integrate its tangential components to get $alpha_0$, smoothly in the parameter $I$. Then $Omega=dif I∧dif alpha_0$ and $-mu B-I dif alpha_0$ is closed. A local primitive supplies $psi_0$. The displayed fields recover the original current and oscillator equations, with $J=sqrt(-det g)(rho/mu)u$ for the target density $rho$. Thus $dif I∧dif B=0$ is the complete local compatibility test in this regular-gradient sector.

On a patch of constant action the stronger condition $dif B=0$ is necessary and sufficient. An isolated critical point of $I$ also requires $dif B=0$ there. Smooth compatibility across a general critical set needs further analysis.

#pagebreak()
= A matched and a rejected preparation on one spacetime
Use a flat spatial three-torus with constant scalar and zero electromagnetic field, $kappa=1$, $k_(i i)=-1$ for each diagonal entry and $k_(x y)=k_(y x)=cos(x)/8$. The Einstein constraints give $E=3-frac((cos x)^2,64)$ and $S_y=-frac(sin x,8)$ with other momentum components zero. Take dust three-velocity $S/E$ and proper density $rho=E(1-abs(S/E)^2)>0$. These smooth timelike constrained data have a local Einstein–dust development. On the initial slice,
$ B=w(x)dif y, quad w=frac(S_y,sqrt(E^2-S_y^2)), quad w' lr((0))=-8/191. $
The solution carries vorticity at the origin. Its pullback in the transported material coordinates is the same $B$ on nearby time slices. #link("https://arxiv.org/pdf/gr-qc/0605096")[Choquet-Bruhat and Friedrich, Theorem 2.1 and Corollary 2.2.]

Choose $I=I_0+a w(x)$ for fixed positive $a$ and $I_0$. Shrink the patch to preserve $I>0$. The following labels give an explicit lift.
$ C=mu/a+omega w, quad alpha_0=-C y, quad psi_0=(I C-mu w)y. $
Differentiating gives $dif psi_0+I dif alpha_0=-mu w dif y$. The action varies across these trajectories, yet their total gravitating density agrees exactly with the target after the particle number density is chosen as $rho/mu$.

Now prescribe $I=I_0+epsilon z$ on the same material patch, with $epsilon>0$, and again adjust the number density to keep the same target stress. At the origin the coefficient of $dif x∧dif y∧dif z$ in $dif I∧dif B$ is $-8epsilon/191$. No choice of phase origin or current potential can realize this preparation in the original source law. The target spacetime, density and velocity are unchanged in this comparison.

Ordinary GR with neutral pressureless dust places no condition on an additional advected calorimetric label uncoupled from its stress. The affine oscillator makes its action part of the mass and of the contact equation. If its energy is physically observable, the incompatible orientation of action gradient and vorticity would reject this oscillator interpretation in that regime. This is a consequence derived from the adopted source law. The treatment assumes access to an actual realization of the specified oscillator, and no such measurement enters this calculation. Relativistic variational formulations using further material labels have a different set of source data. #link("https://arxiv.org/pdf/gr-qc/9304026")[Brown, “Action functionals for relativistic perfect fluids,” §6.3.]
