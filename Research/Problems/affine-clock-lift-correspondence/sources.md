# Sources for the clock-lift correspondence

The [article](note.pdf) contains the complete argument. The [claim map](claim-map.json) gives exact section locators, accepted source versions and separate evidence for each central result. The [source inventory](source-evidence.json) uses paths relative to the project root and SHA-256 digests. Research records, code and internal review have distinct roles.

| Article sections | Source and contribution |
| --- | --- |
| 1–3 | The [previous Cauchy study](../affine-incremental-cauchy-evolution/note.pdf) specifies the incremental action, its variation and the regular inverse. The [magnetic study](../affine-magnetic-compression-selection/note.pdf) distinguishes the direct and incremental couplings. The [vacuum study](../affine-vacuum-coverage-and-scale/note.pdf) gives the separate scale and zero-current limits. |
| 4–5 | The accepted local synthesis constructs normalized oscillator disk coordinates, gives their smooth inverse at zero amplitude, proves contact transport and distinguishes the two changes of initial clock section. The [independent transport program](calculations/reslicing.py) checks the exact residual changes. |
| 6 and 11 | Graham and Henyey established the local Clebsch obstruction, and Deng, Hou and Yu give the determinant criterion on p. 429. The constrained Einstein–dust torus has a regular gravitational inverse and a rotation zero that excludes original material clocks on its neighborhood for either nonzero sign. The [weighted finite theorem](lean/AEtherFlow/Finite/ClockLiftCorrespondence.lean) proves the algebraic obstruction to a nonsingular derivative at a represented zero. |
| 7 | Brown supplies variational fluid-label context and Yoshida treats generalized Clebsch completeness. The explicit local constructions and the pointwise prescribed oscillator lower bound are from this study. |
| 8–10.1 | Minguzzi treats Einstein synchronization in an observer frame. The oriented arrays, cutoff counterexample and quantitative zero-localization test belong to this study. Section 10.1 prints both exact certificate columns. The [primary controls](calculations/clock_controls.py), [independent interval calculation](calculations/timing_enclosure.py), and [symbolic cutoff calculation](calculations/cutoff_symbolic.py) reproduce the predictions. The [six-case certificate](calculations/interval-certificate.json) includes the original four cases and the two additional signed or zero controls. |

## Primary scientific references

Graham and Henyey (2000) prove failure of a Clebsch representation near a generic zero of vorticity. Deng, Hou and Yu (2005) reproduce the determinant consequence in section 2. [Graham and Henyey](https://doi.org/10.1063/1.870331) · [Deng, Hou and Yu, p. 429](https://www.math.ualberta.ca/~xinweiyu/papers/deng_jian-hou_t_y-yu_xinwei_2005_a.pdf#page=3)

Brown (1993) gives variational current and fluid-label actions. Yoshida (2009) discusses completeness under domain and boundary conditions. The article proves the needed assertions on its own small coordinate box. [Brown](https://doi.org/10.1088/0264-9381/10/8/017) · [Yoshida](https://doi.org/10.1063/1.3256125)

Choquet-Bruhat and Friedrich (2006), Theorem 2.1 and Corollary 2.2, supply local Einstein–dust development of the stated constrained timelike torus data. Minguzzi (2003) studies synchronization for an observer frame. [Choquet-Bruhat and Friedrich](https://arxiv.org/pdf/gr-qc/0605096) · [Minguzzi](https://doi.org/10.1088/0264-9381/20/11/332)

## Formal provenance and research status

The exact declaration is `AEtherFlow.Finite.ClockLiftCorrespondence.weighted_clebsch_singular_at_zero`. Its approved editable source has SHA-256 `2e2a712cd8b1704f9eab7cf4788eee6f346768c7230eaf5700419df11a472f50`. The independently fixed type matched the exported declaration. The dependency audit identified `propext`, `Classical.choice` and `Quot.sound`. A separate fresh kernel pass rechecked the compiled object. The [formal evidence](lean/proof-evidence.json) identifies each check and the independent evaluations of scientific meaning and nonvacuity. [Central source](../../../aether-flow-ontology/lean/AEtherFlow/Finite/ClockLiftCorrespondence.lean)

The article implements scientific acceptance `CL-ACCEPT-SCIENCE-V1`, recorded at Task revision 61. The project director proposed the cutoff competitor. Two scientific candidates and separate first assessments fed the accepted synthesis. A distinct article editor supplied this edition and performed its build and page review. The original independent reader verified the revised timing table, and the separate technical referee passed the nine article claims and the finite theorem. The manager approved this exact R2 edition for internal delivery. [Signed article correspondence](correspondence.json) · [Signed finite correspondence](lean/weighted-jet-correspondence.json) · [Qualified delivery receipt](delivery.json)
