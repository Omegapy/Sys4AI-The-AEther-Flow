# A first-order Cauchy argument for the moving scalar and neutral dust

A published theorem for first-order quasilinear systems gives an alternative way to test the local evolution of the surviving affine law. The central difficulty is that differentiating the Einstein source exposes a gradient of the dust density. The construction below keeps that gradient in the principal matrix. A timelike velocity separates its transport speed from both wave speeds. The result concerns a smooth periodic reduced metric problem and the corresponding local source patches. It is a preliminary derivation for independent review. [Disconzi and Shao, hypotheses A1–A4 and Theorems 2.4–2.6](https://arxiv.org/pdf/2308.09851)

## Metric and matter in a fixed gauge

Use a spacelike time coordinate and a flat reference connection on a coordinate three-torus. Take wave coordinates for the metric and the reduced Maxwell equation \(\nabla_aF^a{}_b+\partial_b C=0\), with \(F=dA\), \(C=g^{ac}\widehat\nabla_a A_c\). Together with the covariant massless scalar wave and the reduced trace-reversed Einstein equations, all fifteen components \(f=(g_{ab},A_a,\phi)\) satisfy
\[
 g^{ab}\partial_a\partial_b f=G_f(g,\partial g,A,\partial A,\phi,\partial\phi,b,N).
\]
The reference-gauge form cancels the electromagnetic mixed second derivatives of \(A\) and introduces only first derivatives of \(g\). Only the Einstein equations depend on \(N\). Here \(b^i=u^i/u^0\), \(D=\partial_t+b^i\partial_i\), \(N=\sqrt{-g}\rho u^0\), and \(u^0=(-g_{ab}(1,b)^a(1,b)^b)^{-1/2}\). Neutral dust obeys \(Db^i=-\Gamma^i_{\alpha\beta}(1,b)^\alpha(1,b)^\beta+b^i\Gamma^0_{\alpha\beta}(1,b)^\alpha(1,b)^\beta\), and \(DN=-N\partial_i b^i\). These are smooth expressions in the indicated variables on the timelike positive-density domain.

For each component use \(p=\partial_t f,\ s_j=\partial_j f\) and the equations
\[
 Df=p+b^j s_j,\qquad D s_j=\partial_j p+b^k\partial_j s_k,\qquad
 \partial_t p=-2g^{0i}\partial_i p/g^{00}-g^{ij}\partial_i s_j/g^{00}+G_f/g^{00}.
\]
The equation for \(s_j\) uses the freedom to propagate its spatial curl constraints with the dust. It introduces no derivatives of \(b\) into the wave block. If \(c_j=\partial_j f-s_j\), then \(D c_j=-(\partial_j b^k)c_k\). Consistent initial jets therefore recover the original second-order equation. A choice that introduces separate stationary curl modes would need to examine crossings between those modes and moving dust.

## Retaining the density gradient

Write \(z=(f,p,s,b)\) for all variables except \(N\). The equations above take the form \(z_t=A^j(z)\partial_j z+G(z,N)\) where \(G_N\) has nonzero entries only in the Einstein \(p\) equations. Adjoin independent variables \(w_i\) representing each spatial derivative \(\partial_i z\), with
\[
 (w_i)_t=A^j\partial_j w_i + (d_z A^j[w_i])w_j +G_z w_i+G_N\partial_iN,\qquad
 DN=-N\sum_i(w_i)^{b^i}.
\]
The augmented equations are local and first order in both space and time. Their coefficients depend only on the unknowns. For \(c_i=\partial_i z-w_i\), subtraction gives \( (c_i)_t=A^j\partial_j c_i+G_z c_i+(dA^j[c_i])\partial_j z+(dA^j[w_i])c_j\). The gradient of \(N\) cancels. Uniqueness of this linear homogeneous system on a smooth background propagates \(c_i=0\).

For any nonzero spatial covector \(n\) define \(a=b^in_i,\ h=-2g^{0i}n_i/g^{00},\ L^j=-g^{ij}n_i/g^{00}\). With the spatial frequency convention of the right-hand side \(z_t=A(\partial)z+\cdots\), the wave matrix on \((p,s)\) is
\[
 W(n)=\begin{pmatrix}h&L^\top\\ n&n b^\top-aI\end{pmatrix}.
\]
Its two wave roots solve \(\lambda^2-h\lambda-L\cdot n=0\), with vectors \((\lambda,n)\). Put \(\delta=L\cdot n-a(h+a)\). The identity \(\delta=-g^{-1}((-a,n),(-a,n))/g^{00}>0\) follows because the nonzero covector annihilates the timelike vector \((1,b)\) and \(g^{00}<0\). Thus the material root \(-a\) lies strictly between both wave roots. Its wave-block eigenspace consists of \(p=-b\cdot s\), \((L-(h+a)b)\cdot s=0\), of dimension two.

For each differentiated Einstein wave the density introduces one column \((c,0)\), with \(c=(G_f/g^{00})_N n_i\) for the derivative under consideration. The same single density variable feeds all those blocks. The equation \((W+aI)(p_*,s_*)=-(c,0)\) is solved by \(s_*=-cn/\delta,\ p_*=-b\cdot s_*\). Subtracting these components times \(N\) splits the density column in every block at once. All remaining \(f,b,N\) slots transport at \(-a\). The whole matrix is diagonalizable with three real, smooth, nonintersecting speeds for every nonzero \(n\). In the sign convention \(U_t+\widetilde A^i\partial_iU=R\) all three eigenvalues change sign together. The spectral projectors are smooth polynomials of the symbol and these three eigenvalues with denominators given by root differences. This avoids a global choice of transverse basis.

## Existence, constraints and the source patch

On a bounded open set of states whose closure lies within the Lorentzian and timelike domain, the smooth coefficients and all derivatives required in A1–A2 are bounded. The explicit matrix gives A3–A4. Start from data a positive distance inside that set on the torus. For the augmented system Theorems 2.4 and 2.5 give a common short interval, uniqueness and continuous dependence in \(H^r\), \(r>5/2\). One can choose integer \(r\ge4\) for the differentiations above. Consistent data have \(f\in H^{r+2},\ \partial_t f,b\in H^{r+1},\ N\in H^r\), with \(u^0,\rho\) obtained algebraically. The \(H^r\) norm of their initial augmented jets is controlled by those graded norms. The converse control follows from the spatial jet identities and the equivalent inhomogeneous Sobolev norms. Smooth data retain smoothness on a lower-order common interval by higher-order continuation while the \(C^1\) norm and state margin stay controlled. [First-order existence, stability and continuation theorems](https://arxiv.org/pdf/2308.09851)

The Einstein and Maxwell subsidiary equations still have to be imposed. With initially zero coordinate gauge, electromagnetic gauge, Einstein constraints and Gauss constraints, their homogeneous wave equations recover the original metric system. Timelike dust, positive density, the Jacobian of its Lagrangian flow and the selected algebraic inverse keep positive margins on a shorter slab about a compact initial patch. The source lift requires its own initial oscillator contact equation. This argument parametrizes admissible affine solutions by compatible metric and matter data plus a choice of clock preparation. Arbitrary independent connection jets would require a further inverse-data result. The existing null-field example tests a different boundary at which the metric Cauchy system may stay regular. [Gauge subsidiary equations](../smooth-scalar-evolution/evolution.typ) · [Constrained data](../mixed-cauchy-data/mixed-data.md) · [Initial material compatibility](../prepared-data-lift/prepared.typ) · [Exact matrix check](check_symbol.py)
