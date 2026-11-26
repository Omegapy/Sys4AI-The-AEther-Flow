# Mathematical comparison with the versioned prestrain study

**Verdict — pass.** The candidate establishes the two off-axis speed orderings, the axial degeneracy and the full covector factorization on its stated interval. I found no mathematical correction required for this version. The two derivations use different sufficient strain bounds. Both bounds hold, and the physical controls in my sealed return lie within both.

## Versions and access

| Reviewed object | SHA-256 |
| --- | --- |
| Released primary nominal-stress derivation | 8284a18f12164a86de0e697c679ac530c2c84f8035f2db528042e2bdfc9410e5 |
| Four-page PDF | 10f16ce91d8c90fa030751c9a176d16f20fa10ba959a8cd5272a9f5668ab8e95 |
| Corresponding editable Typst source | 82af461fb0c1aeb8ce67be9adc3cd11cb6a285006fbdd06eacde3a4d67f5b8c8 |
| My sealed first derivation | 10260f89dd533d71484639ab93e318e0d05235c67b94b19821a3aaec58f454b6 |
| My sealed energy program | 45b5b2cfd78eb240143a9f7e6c825928ecc5227c54bf6b203ecc73fb1ee32217 |
| Manager's exact cross-calculation record | 4c7a97b88fb37200f537496dafd1ba25f05301432301af2200d6f5fdb7b87210 |
| Mathematical comparison input packet | 5b376aec350441c9aa55f0fbd4a76f1228dc42d3534592862e65fd7c971188fe |

I checked the hashes of all 30 context references in the registered handoff against the working files, reopened the primary derivation, extracted the four PDF pages and viewed a fresh four-page raster of those bytes. The retained production record and its individual page observations name the same PDF. My initial derivation and program already had their sealed hashes before this comparison. The original exposure statement applies, including the shared model and prior planning expectations. I had no other assessor's verdict during this review.

## From the imposed strain to all three modes

On page 1 the lateral stretches are held at one by affine support. The stated $S_0$ and $P_0$ are constant and give the correct normal reactions, including the possibility of a vanishing lateral stress at $\ell=0$. The frozen energy contains one field with fixed material time, Euclidean structures, positive reference density and two fixed positive moduli. There is a compatible loaded solution on either side of rest.

The page differentiates both factors in $P=F S$. Contracting its incremental law on the rank-one gradient gives primary equation (1), including the geometric-stress term $(k^{\mathsf T}S_0 k)I$. In my sealed derivation the latter arises from the actual second derivative of $E(F_0+s\,p\otimes k)$. My $L,B,C$ correspond to the primary's $\ell,a,L$ respectively. In a new exact check I differentiated the displayed cubic nominal stress with a four-point centered derivative on orientation-preserving increments and compared all entries to the unchanged independent energy evaluator. All 36 unisolvent tensor comparisons passed. The Hessian is quadratic in stretch, homogeneous linear in the two moduli and a quadratic form in the spatial covector. The nodes determine its coefficients, while the separate moduli, stretches and directions used for the wave controls provide finite examples.

The page 2 estimate is uniform for arbitrary $K,\mu>0$. The trace and deviatoric subspaces give the two positive eigenvalues $3K,2\mu$ of the symmetric-strain operator. The spectral norm of the prestress is at most $L|d|/2$, since $L\ge|\ell|$. The bounds on the sum and difference of $U_{F_0}$ and $U_I$ give the stated $M=L/2+3\max(3K,2\mu)$. The min–max principle gives acoustic positivity and a compression gap strictly greater than $a|k|^2/2$. The translated zero mode and compatible Fourier evolution are handled separately. Adding $\mu\,\operatorname{tr}\operatorname{cof}F$ supplies a positive Hessian on all gradient components near the affine state. Its flux has identically zero divergence on compatible gradients and its Hessian contributes zero to rank-one waves. The auxiliary energy is used only for the interior Cauchy argument. Smooth local nonlinear existence and finite propagation have the stated neighborhood and time qualifications. The wave speeds belong to the infinitesimal equation at the fixed background.

My independent radius uses $5|\ell|+6\mu$ in place of $M$. Neither estimate claims a maximal interval. For $\mu=1$, the following are exact bounds on $|\lambda^2-1|$.

| $K$ | Primary radius | Independent radius |
| --- | --- | --- |
| $2$ | $3/236$ | $3/152$ |
| $2/3$ | $1/28$ | $1/24$ |
| $1/6$ | $1/54$ | $1/68$ |

At $511/512$ and $513/512$ the signed strain parameters are $-1023/262144$ and $1025/262144$. Each satisfies all the applicable bounds. The energy program's polynomial-identification nodes $3/4,1,5/4$ need an orientation-preserving input to evaluate that polynomial. The analysis assigns physical propagation only inside the admitted window. As an adverse control, my energy Hessian independently gives axial shear stiffness $-31/3750$ at $K=100,\mu=1,\lambda=99/100$, outside the primary interval. The distinction matters even for a one-percent change of stretch.

The meridional $2\times2$ block, its two roots and the azimuthal eigenvalue on page 2 match my independent block after normalizing $k$. Its determinant is $a\mu d\,|k|^2 |k_\perp|^2$. Since the upper shift is positive, this proves every row of the page 3 table. The meridional eigenprojectors and the linearized Jacobian agree with my formulas. In particular primary equation (5), with its nonzero oblique cross-coupling, rules out a volume-free meridional eigenmode at nonzero strain. The compression-connected mode carries dilation, and both shear polarizations retain zero dilation at the axis and equator. At an oblique normal the meridional shear carries dilation and its partner remains volume-free.

The statements about proper rotations fixing an *oriented* normal on page 3 are accurate. The strained background preserves the unoriented axial line. The axial normal retains continuous transverse rotations. For a perpendicular normal, a half-turn about the normal reverses the axial vector but preserves its line and both transverse eigenlines. For an oblique normal with nonzero axial and radial components, only identity can preserve that normal and the axial line. The algebraic root product excludes any extra accidental equality.

## Coordinates, polynomial factors and interpretation

The push-forward of stiffness and density on page 3 gives $Q'(\kappa)=Q(k)/\lambda$, $\rho'=\rho/\lambda$, $\kappa=F_0^{-\mathsf T}k$ and the same $\omega,p$ for both probes. The fractional dilation is $f'p\cdot\kappa$. The factor $5/\sqrt{9/\lambda^2+16}$ applies to the displayed oblique normal. For an arbitrary reference unit normal the multiplier is $1/|F_0^{-\mathsf T}n|$, as stated in the primary companion. The common multiplier preserves ordering without making a claim about a pulse ray.

On page 4 the azimuthal quadratic has one negative and three positive coefficients on the admitted interval. The other two sheets have no real quadratic factor at nonzero strain. The discriminant's mixed coefficient exceeds twice the product of its two positive end square roots. This is equivalent to my nonzero discriminant-coefficient identity in first-return equation (4). The rotation argument is sufficient even for tilted factors. A real linear factor would force zero frequency for a nonzero $k$. Connected axial rotations preserve each normalized irreducible quadratic. The odd powers of frequency then require either zero tilt or identical spatial terms. The latter force equal in-plane branches at the equator, contradicting the established gap. My separate continuity argument, using the four globally ordered real roots and simultaneous covector reversal, gives the same exclusion. At rest the double shear factor has the necessary two-dimensional eigenspace. Both arguments cover $\ell=0$.

The rendered note supplies the principal equations, stability estimate, symmetry groups, full-direction proof, characteristic obstruction and physical scope. The primary companion expands the null-Hessian argument, the all-direction speed-conversion factor and the technical tracer for an exactly transverse preparation. My independently differentiated stored energy supplies a second route beyond the nominal-stress calculations reported on page 4. I reran its 36 tensor comparisons, 125 discriminant-identity points and 36 exact state/direction controls successfully. Those checks and the full proof support the stated local elastic conclusion. For the proposed ontology the remaining requirement is a physically motivated common factor, independent modes and well-posed evolution on an open set of admitted states. A restricted state family needs dynamics maintaining the restriction under the allowed probes. The candidate gives these scope conditions without importing clocks, independent matter sectors or Einstein dynamics from a GR benchmark.
