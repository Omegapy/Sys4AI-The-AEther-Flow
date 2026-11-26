# Reproduce the acoustic calculation

The [standalone verifier](verify.py) computes the full acoustic matrix twice. One calculation differentiates the nominal traction. The other samples the scalar stored energy and reconstructs the matrix from its directional curvatures. Both start with the same finite elastic law and the same affine deformation. The program also compares their matrices directly with the tensor used in the note.

## Run the exact checks

From the project root, run

```sh
.venv/bin/python -B Research/Problems/shear-prestrain/verify.py
```

For a standalone run, put `verify.py` and its adjacent `source-spec.md` in one directory and run `python3 -B verify.py` there. The program uses Python 3.10 or later and its standard library. Use ordinary execution so assertions are active. On the reviewed inputs it prints

```text
Frozen source SHA-256 9aaf8de217221dbffd7d869ed1acf29f0a4879c0001efa3a106538f86f1be3de
Direct nominal-stress/energy comparisons: 36 full tensors passed.
Discriminant coefficient identity: 125 exact triples passed.
Wave controls inside the primary interval: 63 nominal and 36 energy cases passed.
Current stiffness, density and Jacobian readout: both oblique test states passed.
Physical readouts and quadratic-sheet residuals: 10 common-window cases passed.
Outside the admitted interval: K/mu=100, lambda=99/100, axial shear stiffness = -31/3750 mu.
```

The [source specification](source-spec.md) has SHA-256 `9aaf8de217221dbffd7d869ed1acf29f0a4879c0001efa3a106538f86f1be3de`. The script checks that digest before evaluating the law. This version of `verify.py` has SHA-256 `d65c28515758dbe4f9d59af293ac70afa962192301ea37f5aefdb43fccf5e0f1`.

## How the two derivatives are independent

For the nominal calculation, form the actual first Piola stress $P(F)=FS(F)$ and evaluate its traction $P(F_0+s\,p\otimes k)k$ along each coordinate polarization $p$. The stress is a cubic polynomial in $s$, so its four-node centered first derivative is exact. The three traction derivatives give the three columns of $Q(k)$. Both the geometric prestress term and the incremental constitutive term survive differentiation. [Original nominal-stress program](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/work/primary/nominal_check.py)

The energy calculation evaluates $W(F_0+s\,p\otimes k)$ from the Green strain and its deviatoric part. The strain is quadratic in $s$ and the energy is at most quartic. Five centered rational energy samples give its exact second derivative, $p^\mathsf{T}Q(k)p$. Three unit polarizations give the diagonal entries. Three pair sums, with the diagonals subtracted, give the off-diagonal entries by polarization. Every energy and stress evaluation checks that its gradient has positive determinant. The energy calculation makes no call to the nominal-stress function or a proposed acoustic matrix. [Original energy program](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/work/math/energy_check.py)

Each matrix entry is of degree at most two in $\lambda$, homogeneous linear in $(K,\mu)$ and homogeneous quadratic in $k$. The product of three stretches $(3/4,1,5/4)$, two linearly independent modulus pairs $(1,1),(2,1)$ and six covectors yields 36 inputs. The covectors are the three coordinate axes and their three pairwise sums. Together these values determine every coefficient, which makes the entry-by-entry equality a polynomial identity within this law. Some identification inputs lie outside the propagation interval. They serve as algebraic evaluation points.

## What the remaining checks establish

- **Spectrum and signs.** At each of the 63 nominal and 36 energy wave controls, the program brackets the two in-plane stiffness roots and checks the azimuthal stiffness against the same near-rest bounds. Each chosen input is inside the primary interval. The determinant is tested at four distinct rational values of $z=\rho\omega^2$, enough to determine its cubic at that input. The grids include rest, both axial senses, a perpendicular normal, and $n=(3/5,4/5,0)$ under both strain signs. The nominal grid also rotates the transverse part out of the coordinate plane.
- **Eigenvectors and volume.** At the oblique normal the two components of $(B-tI)p$ reduce exactly to zero modulo the quadratic for the in-plane eigenvalue shift $t$. This checks both eigenvectors without rounding their square roots. A meridional zero-dilation trial and the azimuthal eigenvector distinguish a pure mode from a mixed preparation. Ten physical controls independently test the determinant volume readout and both proposed quadratic-sheet residuals in the common interval. [Physical first-return program](../../../Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/work/physical/physical_check.py)
- **Coordinate change.** For $\lambda=511/512,513/512$, $K=2,\mu=1,\rho=7/3$ and the rational oblique normal, the program pushes forward both indices of the material stiffness contracted with the wave covector, includes the reference-to-current volume factor, and uses $\rho_\mathrm{cur}=\rho/\lambda$. The resulting mass-normalized matrices agree entry by entry. The Jacobian change of the placement agrees with $\lambda p\cdot F_0^{-\mathsf T}n$ for a basis of displacement amplitudes.
- **Factorization.** The discriminant-coefficient residual has degree at most four separately in $\lambda^2,K,\mu$. Five values in each variable, $1$ through $5$, give 125 rational checks of its polynomial identity. The signs of the coefficients for positive moduli and the proof excluding tilted factors establish the real irreducibility of the nonrest quartic. [Full covector argument](note.pdf)
- **Stability and its limits.** A uniform operator estimate and the positive augmented Hessian establish the all-normal stiffness lower bound, the compression gap and the local compatible evolution on the primary interval. At $K=100\mu$ and $\lambda=0.99$ the exact axial shear stiffness is $-31\mu/3750$. This out-of-window example diagnoses loss of positivity when a large bulk modulus makes a small percentage compression too large. [Acoustic bounds and adverse control](../../../Verification/shear-prestrain/TASK-20261125-B625E5C6/manager/analytical-readback.md)

The integration retains the formulas and independent derivation routes in three earlier programs. Their SHA-256 digests are `695289d3436cfa951aa2922ba8857d04a523609ef54de54090920e3b8547b593` for the nominal calculation, `45b5b2cfd78eb240143a9f7e6c825928ecc5227c54bf6b203ecc73fb1ee32217` for the energy calculation, and `f0029de1233670dbf7edbcc3cff6242fe5ecf1c5f8f4251b5a23d541200bfbe0` for the physical readouts. The manager also ran the two original files directly against one another before the standalone version was assembled. [Direct comparison program](../../../Verification/shear-prestrain/TASK-20261125-B625E5C6/manager/compare-derivations.py) · [Recorded direct output](../../../Verification/shear-prestrain/TASK-20261125-B625E5C6/manager/cross-calculation.json) · [Scientific review](review.md)
