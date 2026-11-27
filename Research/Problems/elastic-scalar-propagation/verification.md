# Reproduce the elastic–scalar wavefront controls

The [paper](note.pdf) gives the analytic argument for all material directions
and both signs of frequency on the admitted neighborhood. The two programs
below test finite cases. They use rational arithmetic for the matrices,
stress, determinants and other exact quantities. Their decimal squared speeds
are descriptive approximations.

Run these commands from this directory with Python 3.12. The observed run
used Python 3.12.13 and the standard library.

```sh
python3 -B verify_balance.py
python3 -B verify_variation.py
```

From the project root, use the prepared interpreter.

```sh
.venv/bin/python -B Research/Problems/elastic-scalar-propagation/verify_balance.py
.venv/bin/python -B Research/Problems/elastic-scalar-propagation/verify_variation.py
```

Both commands exited with status 0 and empty standard error.

| Program | Source SHA-256 | Observed stdout SHA-256 |
| --- | --- | --- |
| [Balance](verify_balance.py) | `225bdc4616604cd82b310a6e9e38655d03818c27f62c1af2781c991b1fdf5b0a` | `3bcd08e3d05cf27efb1b18e12fc6c1a53d27ec241f581bd7d42dcb1808ebcc81` |
| [Variation](verify_variation.py) | `10c4244fb640557407529fb3eb7a306e59757cd6e2a624a50ea5b090e0984449` | `24fe143a2f7d163247b3e0ecd35555c59f6ad6118fd8e6490569d85cd5de1600` |

The balance program produces the archived JSON bytes. Its oblique covector
has material components `(2, 1, -2)` and the signed tests include `ω = ±3`
with both time and space mixing. Its second stretch has `J = 65/64`,
`ε = 1/32` and a zero-gradient squared-speed split of `1/2048`. The
gradient `e₁/64` gives coupling `1/2048` along `e₁`. The checked full
gradient form has positive elimination pivots in the reported controls.
The independent balance review evaluates the closed-path shifted-stress
coefficient and the exact reduced determinant.
[Archived balance output](../../../Tasks/Task-classify-shared-propagation-of-elastic-shear-and-an-independ-2026-11-27--FEC7F73D/artifacts/orchestration/work/balance/replay.json) ·
[Independent balance check](../../../Tasks/Task-classify-shared-propagation-of-elastic-shear-and-an-independ-2026-11-27--FEC7F73D/artifacts/orchestration/work/check_balance/independent-controls.json)

The variation program’s complete JSON payload equals the archived
`observed_result` object. It makes 45 exact matrix and determinant
comparisons and nine potential-dependent stress comparisons. It reports
reduced-block ranks one and two on the shear sheets at matched rest and in
the splitting control respectively, corresponding to full-pencil nullities
three and two. Its main stretch is `J = 101/100`. The zero-gradient
split is `1/1000`. With gradient `e₁/20` the nominal stress diagonal
is `(16181/808000, 101/800000, 101/800000)` and the outward scalar flux
uses the vector `(1001/20000)e₁`. Along `e₁` the reduced squared-speed
matrix has diagonals `20201/10201`, `1001/1000` and off-diagonal
`1/200`. The independent exact replay reproduced the positive determinant
`389799/408040000` of this matrix minus the identity and the full spatial
energy lower bound `387899/400000`.
[Archived variation result](../../../Tasks/Task-classify-shared-propagation-of-elastic-shear-and-an-independ-2026-11-27--FEC7F73D/artifacts/orchestration/work/variation/verification-result.json) ·
[Independent variation check](../../../Tasks/Task-classify-shared-propagation-of-elastic-shear-and-an-independ-2026-11-27--FEC7F73D/artifacts/orchestration/work/check_variation/independent-controls.json)

The earlier elastic control gives the two transverse polarizations, the
determinant null term, and the flat propagation representative. The
coupled analysis adds one independent scalar and distinguishes the
restricted constant-scalar match from the open-state classification.
[Elastic control](../shared-shear-cone/note.pdf)

The archived balance and rank-one variation derivations were reviewed
independently at their pinned candidate versions. The synthesis record
links each scientific review and its preserved first assessment to the
original derivation and records the exact supporting computations. The
implementation replay record gives the commands, SHA-256 comparisons,
and archived outputs for this edition.
[Balance review](../../../Tasks/Task-classify-shared-propagation-of-elastic-shear-and-an-independ-2026-11-27--FEC7F73D/artifacts/orchestration/BAL-REVIEW.json) ·
[Variation review](../../../Tasks/Task-classify-shared-propagation-of-elastic-shear-and-an-independ-2026-11-27--FEC7F73D/artifacts/orchestration/VAR-REVIEW.json) ·
[Scientific source and review map](../../../Tasks/Task-classify-shared-propagation-of-elastic-shear-and-an-independ-2026-11-27--FEC7F73D/artifacts/orchestration/SYN-ELASTIC-R1.json) ·
[Edition 2 replay](../../../Verification/elastic-scalar-propagation/TASK-20261127-FEC7F73D/work/implement/edition-2/verifier-replay.json)
