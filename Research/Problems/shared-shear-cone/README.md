# What protects a shared shear cone?

A distorted elastic body can have different wave speeds along different directions and still carry two transverse polarizations at exactly the same speed in each direction. This study derives that equality for one compressible material law, tests which changes preserve it, and asks what geometry its wavefronts determine. [Read the paper](note.pdf) · [Editable Typst source](note.typ) · [Bibliography](references.bib)

The setting is a three-dimensional, conservatively elastic material with constant moduli and reference density. The results hold for infinitesimal disturbances on a common open neighborhood of the undeformed state. Agreement of all resting elastic measurements permits another material to split the two waves after a small strain. The paper also explains why compatible motion of the first material gives a shear cone with a flat representative. [Scientific finding and next physical question](scientific-finding.md)

Run the two independent calculations from this folder with Python 3.10 or newer.

```sh
python3 -B verify.py
```

The program includes both computations and its input data in one file. [Standalone verifier](verify.py) · [Exact inputs and observed results](verification.md) · [Derivations, independent assessments and edition history](review.md) · [Local delivery record](delivery.json)
