# Nominal-stress first return

The eight-page [editable research note](first.typ) and its [matching PDF](first.pdf) contain the primary candidate. They derive both acoustic matrices from incremental nominal traction and account for rest calibration, affine support, three physical branches, two independently excitable shear preparations, the two constitutive controls, moving compatible placements and independent scale. The open-set argument uses a determinant adjustment to construct a positive symmetrizer for compatible evolution. The last page proves that the displayed deformation paths lie in the admitted component. The scientific assertions await exact-candidate comparison.

The [standalone calculator](stress_check.py) requires only Python 3 and its standard library. Run `python3 -B stress_check.py` from this directory. The [observed output](nominal-check-output.txt) is from the project Python 3.12 runtime. For independent matrix comparison, import `material_symbol(f, xi, bulk, mu, eta=0, zeta=0)` or `spatial_symbol(f, k, bulk, mu, eta=0, zeta=0)`. The return is a tuple of three row tuples of exact fractions. Rows of `f` are placement components and columns are material components. Use integer, rational string or Fraction inputs. The two mixture endpoints are the additive material at `eta=0` and the old material at `eta=1`. The logarithmic derivatives are analytic before evaluation. The executable checks exercise finite states and controls; the general identities and the local existence argument are analytic.

The same full-history launch supplied prior exposure to the anticipated additive tensor, the proposed mixture difference and volume protection, and the proposed conformal-flatness restriction. The two frozen predecessor records describe earlier resting and strained controls. This native instance worked independently from the common inputs without reading another current candidate or calculator. The [input and preview record](first-provenance.json) lists the exact baseline, role and writing dependencies, actual prior exposure and eight rendered page digests. Current-version formal proof and experimental measurement were outside this calculation.

The draft PDF compiled with project Typst 0.15.1, the local font directory, system fonts disabled and creation timestamp 0. All eight draft pages were visually observed. The qualified staged delivery and scientific reviews have their own owners.

## First-return files

| File | SHA-256 |
| --- | --- |
| first.typ | `d1e03b2f752a71894f386aa96196545839dd0df1d8cab54eb77ec6e07d3aa76d` |
| first.pdf | `1007b54dcd46cf3d5b9450640a077fbfb1464566b7d58776927181065f22e900` |
| references.bib | `ec60769fba9eb9cfa72039f9f2093e648b70b778f59cca8a6acea952768d4bd4` |
| stress_check.py | `e00e6c9ba16d5080078eb6ab1f3bd58b04a90f960bb0fa83ba5da73dcb500b85` |
| nominal-check-output.txt | `09c57b142e079358afc90a3745246e7b5da439cc723aa1bd9c9292b0a3275d3e` |
| first-provenance.json | `3daf0b2b27f4aa0d2ce5824b8814ade6fab6de3234c8d7ff94f91f07c8f2cf6e` |
