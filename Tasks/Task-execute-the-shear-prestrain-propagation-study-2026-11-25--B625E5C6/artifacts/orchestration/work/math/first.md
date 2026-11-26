# Mathematical first assessment of two shear branches under prestrain

At an unstrained material point both transverse displacement polarizations have the same wavefront speed. A small constrained axial stretch breaks that agreement away from the two axial normals. The sign of the strain determines which polarization is faster. One shear sheet remains quadratic. The other belongs to an irreducible quartic together with the compression-connected sheet. This assessment derives those assertions from the second variation of the frozen stored energy.

## Source, loads and linear experiment

Use the common material event $(t,X)$ and placement $y$. Write $a=e_1$ for the loading axis, $F_0=I+(\lambda-1)a\otimes a$, $v_0=0$, $d=\lambda^2-1$, $L=K-2\mu/3$, $B=L+\mu=K+\mu/3$ and $C=B+\mu$. $K,\mu,\rho>0$ are fixed, $\rho$ measures reference mass density, and $L$ can have either sign or vanish. The source uses Euclidean metrics in both three-dimensional spaces, reference orientation and a preferred material time. These are inputs to the elastic model. The acoustic eigenvalues for unit material normals have pressure units. Dividing by $\rho$ gives squared speed.

The second Piola stress is $S=L\,\operatorname{tr}(E)I+2\mu E$, from $W=L(\operatorname{tr}E)^2/2+\mu E:E$. The nominal stress is $P=FS$. At this background
\[
S_0=d(LI/2+\mu a\otimes a),\qquad P_0=F_0S_0 .
\]
Both are constant. The compatible affine placement $y=F_0X$ has $J_0=\lambda>0$ and solves $\rho y_{tt}=\operatorname{Div}_X P$. Prescribe its affine boundary positions, or apply the nominal tractions $P_0N$ on a finite body's faces with rigid motions fixed as needed. The transverse faces generally carry load when their stretches are held at unity. Disturb a smaller interior ball with smooth compatible displacement and velocity; observe before signals from the perturbation reach the boundary or boundary data can affect the observation. A finite-speed estimate below makes the interior experiment possible. Resting shear modes can be prepared using two independent transverse displacement polarizations. At strain, inject or resolve the actual eigenspaces derived below. Volume and displacement are separate readouts of that preparation.

## The independent energy route

For $H=p\otimes k$, with spatial displacement amplitude $p$ and material spatial covector $k$, set $b=F_0^{\mathsf T}p$. Along $F_0+sH$ the strain is exactly
\[
E(s)=E_0+s\,\operatorname{sym}(b\otimes k)+\tfrac12s^2 |p|^2 k\otimes k.
\]
Thus
\[
\begin{split}
\left.\frac{d^2 W(F_0+sH)}{ds^2}\right|_{0}
&= L(b\cdot k)^2+2\mu|\operatorname{sym}(b\otimes k)|^2
       + |p|^2 k^{\mathsf T} S_0 k\\
&= \mu |k|^2 |F_0^{\mathsf T}p|^2
   +B(p\cdot F_0 k)^2+(k^{\mathsf T}S_0k)|p|^2 .
\end{split}
\]
The prestress term comes from the second derivative of the strain map. Polarization in $p$ gives
\[
Q(k)=(k^{\mathsf T}S_0 k)I+\mu |k|^2F_0F_0^{\mathsf T}
                      +B(F_0k)(F_0k)^{\mathsf T}.                 \tag{1}
\]
Let $A=D_F^2W(F_0)$. The three-component incremental equation is $\rho u_{tt,i}=A_{iA jB}\partial_A\partial_Bu_j$. On $p e^{i(k\cdot X-\omega t)}$ the matrix equation is $(Q(k)-\rho\omega^2 I)p=0$. All components belong to the same underlying displacement field.

## A two-sided admitted interval and well-posed propagation

One sufficient bound, deliberately conservative, is
\[
H_* = 5|L|+6\mu,\qquad
\eta=\min\left\{\tfrac12,\frac{\min(\mu,B)}{4H_*}\right\},\qquad
\sqrt{1-\eta}<\lambda<\sqrt{1+\eta}.                              \tag{2}
\]
For $|d|<1/2$, $\|F_0-I\|_{\rm op}=|\lambda-1|\le |d|$, $\|F_0\|_{\rm op}<5/4$ and $\|F_0\|_F<2$. For any matrix $G$, the Hessian is
\[
A[G,G]=L\,\operatorname{tr}(F_0^{\mathsf T}G)^2+
2\mu|\operatorname{sym}(F_0^{\mathsf T}G)|^2+S_0:G^{\mathsf T}G ,
\]
where the first term uses the square of the scalar trace. Its change from rest is bounded by $H_*|d|\,|G|^2$. In the trace-square difference one factor is bounded by $|d|\,|G|$, the sum factor by $4|G|$. In the symmetrized norm-square difference the factors are bounded by $|d|\,|G|$ and $(1+5/4)|G|$. Finally $\|S_0\|_{\rm op}\le |d|(|L|/2+\mu)$. These three bounds imply the displayed constant.

For unit $n$, (2) and the Rayleigh quotient bound every acoustic eigenvalue shift by less than $\min(\mu,B)/4$ from the corresponding ordered rest value. At rest $Q(n)=\mu I+B n n^{\mathsf T}$, with ordered eigenvalues $\mu,\mu,C$. The minimum at strain is at least $3\mu/4$. The upper branch remains separated from either shear branch by at least $B/2$. These estimates hold simultaneously at every normal and for every choice of positive moduli and reference density.

A positive conserved compatible energy also controls the initial-value problem. Add the constant quadratic form $\mu[(\operatorname{tr}G)^2-\operatorname{tr}(G^2)]$ to $A[G,G]$, using the relaxed identification. Its polarized tensor times a compatible $G=\nabla u$ has zero divergence because mixed derivatives commute. It vanishes on $p\otimes k$. At rest the modified form is $\mu |G|^2+B(\operatorname{tr}G)^2$. On (2) the modified form $\widetilde A$ is at least $3\mu |G|^2/4$ on **all** matrices. The linear system
\[
G_t=\nabla v,\qquad \rho v_t=\operatorname{Div}(\widetilde A G)
\]
has symmetric flux after multiplying the first equation by $\widetilde A$. Spatial curl of $G$ is conserved, and compatible initial data give the required displacement system. Integrating the local energy identity for $(\rho |v|^2+\widetilde A[G,G])/2$ gives uniqueness and continuous dependence, including derivatives. Existence on the full material space also follows by diagonalizing the real symmetric Fourier matrix (1) and taking its matrix cosine and sine propagators, with the continuous zero-frequency limit.

For the symmetric first-order system each flux eigenvalue in a unit normal direction is zero or $\pm\sqrt{\operatorname{eig} Q(n)/\rho}$, by eliminating the velocity or compatible part. Hence the absolute flux through a surface is bounded by the energy density times $V=\sqrt{(C+\min(\mu,B)/4)/\rho}$. The moving-ball energy estimate gives a finite domain of dependence with this material speed bound. A positive interior buffer $\ell$ gives $|t|<\ell/V$. The source supports exact infinitesimal characteristics with linear evolution. For a finite but small smooth perturbation, the same constant null Hessian retains strict positivity by continuity near $F_0$ and supplies a symmetric-hyperbolic local formulation while $J>0$. Smooth compatible data with $(\nabla u,v)$ sufficiently small in $H^s$, $s>5/2$ in three spatial dimensions, have local evolution by the quasilinear symmetric-hyperbolic existence theorem. Its time depends on the data and size of that neighborhood. The tabulated speeds are the background linearization.

## Eigenpolarizations and the volume readout

Put $n=k/|k|$, $c=a\cdot n$, $h=\sqrt{1-c^2}$, and for $h>0$ write $n=c a+h b$ with $b$ a radial transverse unit. Let $w=a\times b$. All eigenvalues in this section refer to $Q(n)$. Define
\[
\tau=\mu+d(L/2+\mu c^2),\qquad m=\mu d,\qquad v=\lambda c\,a+h\,b .
\]
The azimuthal polarization $w$ has eigenvalue $\tau$. On the $a,b$ plane, subtract $\tau I$ to obtain
\[
R=\begin{pmatrix}m+B\lambda^2c^2&B\lambda c h\\
B\lambda c h&Bh^2\end{pmatrix},\quad
T=m+B(1+d c^2),\quad D=m B h^2 .
\]
The shifts $z_\pm=(T\pm\sqrt{T^2-4D})/2$ give $q_M=\tau+z_-$ for the meridional shear branch and $q_P=\tau+z_+$ for the compression-connected branch. The ordered spectral gap above shows $q_P-\max(q_M,\tau)\ge B/2$; the eigenvalue continuing $C$ lies in this block because $w$ continues a resting shear vector. In particular $z_+>0$. Write $q_A=\tau$. At oblique normals $0<|c|<1$ a polarization for each in-plane eigenvalue is
\[
p_\pm=(z_\pm-Bh^2)a+B\lambda c h\,b .
\]
These nonzero real vectors can be normalized in placement space. At rest $p_+$ is parallel to $n$ and $p_-$ lies in the transverse plane with $w$. At the axial poles use the whole transverse shear plane and a longitudinal vector $a$. At an equatorial normal use $a$ for meridional shear, $w$ for azimuthal shear, and $b=n$ for compression. Near rest the identification across strained states is by polarization and limit, including reversal of the ordering of the two shear speeds.

For a plane gradient $p\otimes k$, the incremental volume multiplier is
\[
\delta J=\lambda\,p\cdot g,\qquad g=F_0^{-\mathsf T}k .
\]
An actual plane displacement contributes the common phase and derivative factor $i$. For a unit normal, $g=(c/\lambda)a+h b$. All azimuthal shear has zero volume readout. At rest all transverse shear does. At any strained axial or equatorial normal, the shear readouts vanish and compression gives a nonzero readout. At a strained oblique normal a zero-volume vector in the meridional plane is $p_0=-\lambda h\,a+c b$. Direct substitution gives
\[
g\cdot Q(n)p_0=-C d c h \ne 0 .
\]
Hence $p_0$ cannot be an eigenvector, and both meridional eigenbranches have nonzero volume signal. Preparing a zero-volume in-plane disturbance there excites a superposition. At a double axial eigenvalue arbitrary transverse starts are admissible, with no distinguished individual shear basis fixed by the equations.

## Direction classification and symmetry

For a unit material normal the phase speeds are $\sqrt{q_j/\rho}$. Their ordering follows from $z_-z_+=\mu d B h^2$. With $z_+>0$, the sign of $q_M-q_A$ is the sign of $d$ off axis. This proves absence of additional isolated or oblique equality directions on (2).

| Material state | Axial $c=+1$ or $-1$ | Equatorial $c=0$ | Oblique $0<|c|<1$ |
| --- | --- | --- | --- |
| $\lambda=1$ | $A=M<P$ | $A=M<P$ | $A=M<P$ |
| $1<\lambda<\sqrt{1+\eta}$ | $A=M<P$ | $A<M<P$ | $A<M<P$ |
| $\sqrt{1-\eta}<\lambda<1$ | $A=M<P$ | $M<A<P$ | $M<A<P$ |

At an equatorial normal the separation $q_M-q_A$ is exactly $m$. Near rest it is $\mu d(1-c^2)+O(d^2)$ for general unit normals, since $z_+=B+O(d)$. Isotropy at rest rotates the transverse plane about any chosen normal. At strain, axial rotations preserve $F_0$ and the axial normal. Their action on its transverse plane forces a symmetric acoustic tensor to be scalar there. For a nonaxial normal the meridional reflection separates $w$ from the plane but does not require equal speeds. The strict inequality comes from the product identity, beyond the symmetry statement.

## Factorization on the full covector space

Use $\xi=(-\omega,k)$ and $u=\rho\omega^2$. Set $x=k_1^2$, $y=k_2^2+k_3^2$, $\tau_k=\mu(x+y)+d[L(x+y)/2+\mu x]$, and
\[
T_k=A x+D_1 y,\quad A=m+B\lambda^2,\quad D_1=m+B,\qquad
U_k=mB(x+y)y .
\]
With the convention $\det(uI-Q)$ the complete homogeneous determinant is
\[
(u-\tau_k)\big[(u-\tau_k)^2-T_k(u-\tau_k)+U_k\big].              \tag{3}
\]
On (2), $\tau_k$ is positive definite in the spatial covector, so $-\rho\omega^2+\tau_k$ is Lorentzian with the common choice of future. At rest (3) is $(u-\mu|k|^2)^2(u-C|k|^2)$, with the double factor supported by two independent physical eigenvectors. For $d\ne0$ the azimuthal sheet is quadratic even though its polarization joins the meridional shear eigenspace on the axis.

The discriminant of the in-plane factor equals
\[
\Delta=A^2 x^2+2(A D_1-2mB)xy+(B-m)^2 y^2 .
\]
A square of a linear form in $x,y$ would require the middle half-coefficient squared to equal the product of the end coefficients. Instead
\[
(A D_1-2mB)^2-A^2(B-m)^2
 =4mB(A^2-A D_1+mB)
 =4\mu B^2 C\lambda^2 d^2>0.                                   \tag{4}
\]
For either positive in-plane frequency and its negative, a Lorentzian quadratic containing the sheet must have zero time-space cross terms: evaluate it at both signs of frequency for each nonzero $k$. Its time-square coefficient is nonzero, since otherwise all spatial quadratic coefficients would also vanish. Normalizing this coefficient forces $\rho\omega_\pm(k)^2$ to be a quadratic in $k$. Axial rotations and axial reflection leave each speed invariant, so that quadratic must be linear in $x,y$. Then $[2(u-\tau_k)-T_k]^2=\Delta$ would be the square of a linear form in $x,y$, contrary to (4). Choosing only the future sheet leads to the same test by applying the quadratic at $k$ and $-k$, which have the same positive speed.

The quartic is in fact irreducible over the real homogeneous covector polynomial ring for each admitted $d\ne0$. At $\omega=0$ it is strictly positive for $k\ne0$, excluding any real linear factor. If it split into two real quadratics, normalize each to be monic in $\omega$; both leading coefficients must be nonzero. At every $k\ne0$ the four roots are real, distinct and ordered by the gap. Each quadratic would pick a fixed pair of those four root labels on the connected space $\mathbb R^3\setminus\{0\}$. Homogeneity under simultaneous reversal $(\omega,k)\mapsto(-\omega,-k)$ and evenness of each speed in $k$ would make that pair opposite signs of one branch. The preceding argument excludes such a quadratic. Homogeneous factorization suffices for a homogeneous polynomial over a field, since the lowest and highest degrees in a product add. There is no exceptional positive modulus ratio in (4), including the case $L=0$. The singular stretch $\lambda=0$ is excluded by orientation. Behavior beyond (2) has not been classified here.

## Identical events and physical scope

The common static map $x=F_0X$ takes $k$ to $\kappa=F_0^{-\mathsf T}k$, with $\omega$ and future $\omega>0$ fixed. Thus (3) in current coordinates uses $k=F_0^{\mathsf T}\kappa$. If the field equation is written per current volume, both inertia and the acoustic matrix acquire the common factor $1/\lambda$. The zero set is unchanged under that rewriting. At the same wavefront the material phase speed is $\omega/|k|$, and the current phase speed is $\omega/|\kappa|$. Their conversion factor is common to all branches. Axial covectors remain axial, and nonaxial covectors remain nonaxial. A ray on a differentiable branch has velocity $\nabla_k\omega$ in material coordinates and $F_0\nabla_k\omega$ in current coordinates. Its direction can differ from the wavefront normal when angular speed varies. The table compares normal wavefront speeds.

This supported family supplies a counterexample to protection of the common resting shear cone by this fixed law under all sufficiently small changes of state. Compression remains a third solution of the same field with an independent speed. A future source model would have to account for a shared Lorentzian characteristic factor with independent physical eigenspaces and well-posed propagation at each state on an open admitted set. The metric could vary with state. Restricting the material to states with the desired property would require a dynamical reason for preserving the restriction under allowed perturbations and loads. This calculation uses no gravitational field equation, clock calibration, separate matter sector or independent rod model.

## Reproducibility and exposure

The companion Python program starts with the frozen energy and extracts the rank-one Hessian from five values of $W(F_0+s\,p\otimes k)$. The polynomial in $s$ has degree at most four. The centered five-point second derivative is therefore exact, with step size chosen to maintain $\det F>0$ at all nodes. Polarizing over the three coordinate vectors and their three pairwise sums reconstructs the symmetric matrix. Each entry is quadratic in $\lambda$, homogeneous linear in $(K,\mu)$ and homogeneous quadratic in $k$. Three distinct stretches, two linearly independent positive modulus pairs and six spatial vectors determining a quadratic form prove identity (1) by unisolvence. These polynomial algebra nodes can reach beyond the physical interval (2) without making a stability claim there. The discriminant residual in (4) has degree at most four in each of $t=\lambda^2,K,\mu$. Five distinct values in each variable prove its polynomial identity independently of floating point.

The program also checks the full determinant at four distinct $u$ values for each chosen cubic, rest and both axial orientations, the transverse ordering for either sign of strain, and an oblique exact eigenvector equation modulo $z^2-Tz+D$ at $(3/5,4/5,0)$. The oblique calculation keeps both real roots through the quotient-ring relation. Exact samples include positive, zero and negative $L$. Uniform positivity and branch separation use the analytic norm proof above. The program checks the common coordinate transformation and the oblique volume test. Its comparison tensor and expected checks came from this assessment's energy derivation.

From the project root run the following with the project interpreter.

~~~text
.venv/bin/python -B Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/work/math/energy_check.py
~~~

The observed output reported 36 unisolvent tensor comparisons, 125 unisolvent triples for the discriminant and 36 exact state/direction controls passed. The file SHA-256 is 45b5b2cfd78eb240143a9f7e6c825928ecc5227c54bf6b203ecc73fb1ee32217. Source SHA-256 is 9aaf8de217221dbffd7d869ed1acf29f0a4879c0001efa3a106538f86f1be3de; common question SHA-256 is 0e628dd6676fff5523c34d244b180fa9b7feee6442509bfbca360906709c2dd8. The neutral baseline is caaa84e2efe0311dfd34c4f9e40a677b65cc9363a48f83fc23628b1992fcf45e.

The native mathematical solver inherited the host model, reasoning effort, project workflow discussions and prior unstrained elastic example. The inherited plan summary mentions an axial-only prediction, and some inherited acceptance language anticipates perpendicular splitting and a possible volume distinction. These stated expectations limit hypothesis-level blinding. The versioned source and question supplied no candidate matrix, sign proof or factorization. I derived the results from that source before any comparison and had no sibling derivation, primary candidate, verdict or new source-specific result in the inherited or consulted material. I read the registered common memory packet and the allowed source specification. I did not open the full plan or TRD in this assignment. The assessment uses exact mathematical reasoning and standard-library computation. It has no Lean certificate. Candidate comparison, senior adjudication, editorial delivery and PDF inspection have separate owners.
