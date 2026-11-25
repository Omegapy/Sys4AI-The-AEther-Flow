# Four calculations in the adopted GR model

Use signature $(-+++)$, $R^a{}_{bcd}V^b=[\nabla_c,\nabla_d]V^a$ in a coordinate basis and $R_{bd}=R^a{}_{bad}$. The action uses length coordinates. The three following examples use $t$ in seconds and $g_{tt}$ with dimensions of speed squared. The speed of light $c>0$ remains explicit. The executable companion contracts metric derivatives directly at sample points using exact fractions. The derivations below give the parameter dependence. [Reproduce the arithmetic](check_controls.py) · [Fixed source versions and PDFs](works.json)

## Variation of the adopted action

Put $A=c^3/(16\pi G)$, $S=A\int\sqrt{-g}(R-2\Lambda)\,d^4x+S_m$ and $h^{ab}=\delta g^{ab}$. Differentiating $g^{ac}g_{cb}=\delta^a_b$ gives $\delta g_{ab}=-g_{ac}g_{bd}h^{cd}$. Jacobi’s determinant identity gives $\delta\sqrt{-g}=-\sqrt{-g}\,g_{ab}h^{ab}/2$. With the Levi-Civita connection the Ricci variation is $\delta R_{ab}=\nabla_r\delta\Gamma^r_{ba}-\nabla_b\delta\Gamma^r_{ra}$. Contracting and using metric compatibility gives a divergence $\nabla_r W^r$ with $W^r=g^{ab}\delta\Gamma^r_{ab}-g^{ar}\delta\Gamma^s_{sa}$. The inverse metric in $R=g^{ab}R_{ab}$ also varies, supplying $R_{ab}h^{ab}$.

The matter law defines physical stress by $T_{ab}=-2c(\sqrt{-g})^{-1}\delta S_m/\delta g^{ab}$, with matter equations and variation boundary conditions specified. For smooth symmetric metric variations supported in the interior, Stokes’ theorem removes the integrated divergence. The integrand paired with $h^{ab}$ becomes
$$
\sqrt{-g}\left[A(G_{ab}+\Lambda g_{ab})-\frac{T_{ab}}{2c}\right].
$$
For arbitrary compactly supported component tests and a continuous coefficient, the fundamental lemma sets this coefficient to zero pointwise. With weaker locally integrable coefficients, the conclusion first holds distributionally and almost everywhere. A finite boundary needs suitable boundary data and action terms. Dividing by $A$ gives $G_{ab}+\Lambda g_{ab}=8\pi G T_{ab}/c^4$. With $x^0=ct$, $d^4x\sqrt{-g}R$ has dimension $L^2$, and $c^3/G$ has dimension $M/T$. Their product has action units. The stress term has curvature units after multiplication by $G/c^4$.

The retained Dynamics paper already shows the stress normalization and compact-support argument. The current Dynamics section *Action and bulk field equation* and its shared file `dynamics-variation.typ` supply the determinant, Ricci and fundamental-lemma steps. The Lean theorem `EinsteinEquation.pointwise_field_equation` starts after one component of the bulk coefficient has been supplied. It proves the coefficient equivalence for real parameters with $c\pi_{\rm arg}G\ne0$. The executable spot check differentiates the determinant independently by permutations.

## FLRW from the metric

Let $ds^2=-c^2dt^2+a(t)^2\gamma_{ij}dx^idx^j$, where $a>0$ is twice differentiable, $x^i$ are dimensionless and the fixed three-metric has sectional curvature $k=-1,0,1$ in the chosen normalization. Write $H=\dot a/a$. Metric derivatives give $\Gamma^t{}_{ij}=a\dot a\gamma_{ij}/c^2$, $\Gamma^i{}_{tj}=H\delta^i_j$, and $\Gamma^i{}_{jl}={}^{(3)}\Gamma^i{}_{jl}$. The remaining components with two time subscripts vanish. Contracting them gives
$$
R_{tt}=-3(\dot H+H^2),\qquad
R_{ij}=\left[(a\ddot a+2\dot a^2)/c^2+2k\right]\gamma_{ij}.
$$
The two time-spatial connection products and the time derivative combine to yield the first term in $R_{ij}$. Its spatial term is $^{(3)}R_{ij}=2k\gamma_{ij}$. Tracing gives $R=6(\ddot a/a+H^2+kc^2/a^2)/c^2$. Thus $G_{tt}=3Q$ and $G_{ij}=-(2\ddot a/a+Q)g_{ij}/c^2$, with $Q=H^2+kc^2/a^2$. The code calculates the spatial curvature term from second derivatives of the stereographic three-metric at its origin for each $k$.

Only now choose comoving perfect fluid with mass-equivalent density $\rho$, pressure $p$, $u=\partial_t$, $u^2=-c^2$. Then $T_{tt}=\rho c^4$ and $T_{ij}=p g_{ij}$. The adopted field equation gives $Q=(8\pi G\rho+\Lambda c^2)/3$ and $\ddot a/a=-4\pi G(\rho+3p/c^2)/3+\Lambda c^2/3$. A static flat scale factor gives zero curvature. The Recovery paper’s *Friedmann equations and acceleration* passage explicitly starts from the two Einstein components. This derivation checks the upstream curvature step in that passage and Part 4 R05. Locally prescribing the scale factor for the metric calculation alone supplies no matter solution.

## Static lapse and support

Choose $ds^2=-N(x)^2c^2dt^2+dx^2+dy^2+dz^2$ with $N>0$ twice differentiable. For fixed spatial coordinates $u^t=N^{-1}$. The nonzero connections are $\Gamma^t{}_{tx}=N'/N$ and $\Gamma^x{}_{tt}=c^2NN'$, with lower-index symmetry understood. Hence $a^x=c^2N'/N$. In the curvature calculation $\partial_x\Gamma^x{}_{tt}=c^2[(N')^2+NN'']$ and the other connection product subtracts $c^2(N')^2$. This yields $R^x{}_{txt}=c^2NN''$ and $R_{ab}u^au^b=c^2N''/N$.

Because $\sqrt{-g}=cN$, the divergence of the acceleration is $N^{-1}\partial_x(Na^x)=c^2N''/N$. It cancels the Ricci focusing term for this shear-free, expansion-free, vorticity-free congruence. A linear positive lapse gives $N''=0$. Every Riemann component vanishes on that patch, while supported observers accelerate wherever $N'\ne0$. The flat limit and a curved quadratic lapse with the same local slope give different curvature at the same support acceleration. This reproduces the physical scope of Geometry’s explicit Raychaudhuri example and Part 4 G29–G33. The input is a diagnostic metric. Matter-field equations would be needed to identify a specified material solution.

## Weak-wave shear and tidal response

In a local linear vacuum TT wave on Minkowski spacetime let $g_{tt}=-c^2$, $g_{ti}=0$, and $g_{ij}=\delta_{ij}+h^{TT}_{ij}+O(\epsilon^2)$. Fixed spatial coordinates define freely falling observers. For amplitude $O(\epsilon)$ over timescale $T$, use derivative control $\dot h=O(\epsilon/T)$, $\ddot h=O(\epsilon/T^2)$, with corresponding bounds on the remainder. Then $B_{ij}=\dot g_{ij}/2$ and the vanishing first-order trace gives $\sigma_{ij}=\dot h^{TT}_{ij}/2+O(\epsilon^2/T)$. The exact time-index curvature expression in this chart is
$$
R_{itjt}=-\tfrac12\ddot g_{ij}+\tfrac14\dot g_{ik} g^{kl}\dot g_{lj}.
$$
It follows by differentiating $\Gamma^i{}_{jt}=g^{ik}\dot g_{kj}/2$, including the derivative of the inverse metric. The quadratic term is $O(\epsilon^2/T^2)$. In vacuum, $E_{ij}=R_{itjt}/c^2=-\ddot h^{TT}_{ij}/(2c^2)+O(\epsilon^2/(c^2T^2))$. Geodesic deviation in a parallel orthonormal frame gives $D^2\xi^i/d\tau^2=\tfrac12\delta^{ik}\ddot h^{TT}_{kj}\xi^j+O(\epsilon^2|\xi|/T^2)$ at leading order in small separation. Fractional arm-length change for a unit spatial direction $n$ is $h^{TT}_{ij}n^in^j/2$ at first order. Strain is dimensionless, shear has units of inverse time and acceleration per separation has units of inverse time squared.

The Geometry paper’s weak-wave passage and Part 4 G44–G46 use the same derivative order and sign. The executable takes the odd part in amplitude for a plus-polarized wave $f(t-z/c)$ at a zero crossing. It recovers opposite transverse tides and zero linearized Ricci curvature. The calculation identifies these observables only for the specified wave and congruence.
