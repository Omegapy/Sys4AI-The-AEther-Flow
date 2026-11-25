# Selected Lean declarations

7 of 7 selected modules compiled and 7 passed fresh kernel replay. The structural exporter completed for 4 modules. The admitted reader supplied exact types and transitive axiom sets for 13 of 18 selected declarations. Of the 13 audited closures, 0 contain sorryAx. The other 5 have no verified axiom inventory in this run.

The package pins Lean 4.34.0 and mathlib commit `5ed2965256430c3649e86755f9576b54eca72435`. The default Lean entry point consists of a comment. The producer explicitly compiled the selected scientific files and their project dependencies in topological order. Each kernel replay used `leanchecker --fresh` on the corresponding fresh object. The separately qualified exporter loaded the compiled object with initializers, extensions and plugins disabled. Its complete-module export includes structural terms and dependency edges. The admitted reader verified this graph before the per-declaration axiom traversal. [Runtime and importer qualification](qualification-input.json) · [Module graph and input hashes](../work/producer/module-inputs.json) · [Declaration-level results](../work/producer/formal-result.json)

## Outcomes by module

| Module | Compiler | Fresh kernel | Export process | Structural reader | Selected declarations |
| --- | --- | --- | --- | --- | ---: |
| `AEtherFlow.Source.Arena` | [passed](../work/producer/stages/compile-Arena.json) | [passed](../work/producer/stages/replay-Arena.json) | [blocked](../work/producer/stages/export-Arena.json) | [not_run](../work/producer/stages/read-Arena.json) | 1 |
| `AEtherFlow.Recovery.LogicalScope` | [passed](../work/producer/stages/compile-LogicalScope.json) | [passed](../work/producer/stages/replay-LogicalScope.json) | [passed](../work/producer/stages/export-LogicalScope.json) | [passed](../work/producer/stages/read-LogicalScope.json) | 4 |
| `AEtherFlow.Recovery.ModelIdentity` | [passed](../work/producer/stages/compile-ModelIdentity.json) | [passed](../work/producer/stages/replay-ModelIdentity.json) | [passed](../work/producer/stages/export-ModelIdentity.json) | [passed](../work/producer/stages/read-ModelIdentity.json) | 4 |
| `AEtherFlow.GRBenchmark.Spacetime` | [passed](../work/producer/stages/compile-Spacetime.json) | [passed](../work/producer/stages/replay-Spacetime.json) | [blocked](../work/producer/stages/export-Spacetime.json) | [not_run](../work/producer/stages/read-Spacetime.json) | 2 |
| `AEtherFlow.GRBenchmark.WeakField` | [passed](../work/producer/stages/compile-WeakField.json) | [passed](../work/producer/stages/replay-WeakField.json) | [passed](../work/producer/stages/export-WeakField.json) | [passed](../work/producer/stages/read-WeakField.json) | 3 |
| `AEtherFlow.GRBenchmark.ProperTime` | [passed](../work/producer/stages/compile-ProperTime.json) | [passed](../work/producer/stages/replay-ProperTime.json) | [blocked](../work/producer/stages/export-ProperTime.json) | [not_run](../work/producer/stages/read-ProperTime.json) | 2 |
| `AEtherFlow.GRBenchmark.EinsteinEquation` | [passed](../work/producer/stages/compile-EinsteinEquation.json) | [passed](../work/producer/stages/replay-EinsteinEquation.json) | [passed](../work/producer/stages/export-EinsteinEquation.json) | [passed](../work/producer/stages/read-EinsteinEquation.json) | 2 |

## Statements, evidence and remaining obligations

Each entry names the manuscript’s consolidated Part 4 claim identifiers. The source link is followed by the one-based line number. A type link opens the exact structural expression, universe parameters and declaration identity emitted by the trusted exporter. Axiom lists follow the exporter’s transitive declaration edges, including the selected root. Physical inputs can appear as hypotheses, structure fields or measurement laws even when an axiom list is empty. [Part 4 claim notes](../../../../aether-flow-ontology/editions/aether-flow-ontology/54f6704a0f23daabd2370e7e7d8c87e4/part-0004.pdf) · [Frozen edition sources](evidence/works.json) · [Exact foundational axiom identities](../work/producer/types/foundation-axioms.json)

### Arena

The native export ended with tool_failure, exit -25 (SIGXFSZ). The output reached 2,000,000,000 bytes. The qualified output ceiling was 2,000,000,000 bytes per operation. Complete-module structural type and transitive axiom evidence remain open for every selected declaration in this module. Its separate kernel replay is recorded above.

**arena_clause_realized** (theorem, A04, F01). The concrete real Euclidean four-space chart model satisfies Arena, has real module dimension four and is nonempty. Its Euclidean structure is part of the mathematical example. A general physical source state with evolution and measurements requires further data. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/Source/Arena.lean) (line 27).


### LogicalScope

**LogicalScope.Obstruction** (definition, F09–F10, C20). For arbitrary state and reconstruction types, every allowed reconstruction fails universal entailment on the supplied state predicate. The definition supplies neither an allowed reconstruction nor a physical state. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/Recovery/LogicalScope.lean) (line 51). Transitive axiom set is empty. [Exact elaborated type](../work/producer/types/AEtherFlow.Recovery.LogicalScope.Obstruction.json).

**LogicalScope.obstruction_excludes_success** (theorem, F09–F10, C20). Assuming the defined obstruction on C, allowed and P, no allowed reconstruction entails P for all admitted states. A single compatible state may still exist. Physical use requires a populated class and a scoped obstruction argument. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/Recovery/LogicalScope.lean) (line 55). Transitive axiom set is empty. [Exact elaborated type](../work/producer/types/AEtherFlow.Recovery.LogicalScope.obstruction_excludes_success.json).

**LogicalScope.empty_class_entails** (theorem, F08–F10). Every target predicate is entailed when admissibility is identically false. This exhibits the logical reason to check that a physical class has members. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/Recovery/LogicalScope.lean) (line 62). Transitive axiom set is empty. [Exact elaborated type](../work/producer/types/AEtherFlow.Recovery.LogicalScope.empty_class_entails.json).

**LogicalScope.mixed_example** (theorem, F08–F10). With both Boolean states admitted, true satisfies the target and false violates it. This supplies a nonempty witness for compatibility coexisting with a counterexample. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/Recovery/LogicalScope.lean) (line 33). Transitive axiom set is empty. [Exact elaborated type](../work/producer/types/AEtherFlow.Recovery.LogicalScope.mixed_example.json).


### ModelIdentity

**ModelIdentity.Correspondence.mk** (constructor, D29, R09). A forward and a backward state map preserve admissibility and every probe at the same parameter for each admitted state. These maps are shared across the probes. The general constructor takes preservation evidence and requires no inverse law. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/Recovery/ModelIdentity.lean) (line 64). Transitive axiom set is empty. [Exact elaborated type](../work/producer/types/AEtherFlow.Recovery.ModelIdentity.Correspondence.mk.json).

**ModelIdentity.observable_ranges_equal** (theorem, D29, R09). For models over common parameter, probe and observation types, a two-sided Correspondence implies equality of their attainable observation sets at each parameter and probe. The direction from correspondence to equal ranges has genuine content. Equality of separate ranges alone does not produce a common state map. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/Recovery/ModelIdentity.lean) (line 92). Transitive axiom set is `Quot.sound`, `propext`. [Exact elaborated type](../work/producer/types/AEtherFlow.Recovery.ModelIdentity.observable_ranges_equal.json).

**ModelIdentity.transportCorrespondence** (definition, D29, R09). An equivalence of state types and the definition of the transported model yield its two maps and all four preservation fields. Identifying an independently specified physical source with such a model remains an application obligation. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/Recovery/ModelIdentity.lean) (line 74). Transitive axiom set is `Quot.sound`, `propext`. [Exact elaborated type](../work/producer/types/AEtherFlow.Recovery.ModelIdentity.transportCorrespondence.json).

**ModelIdentity.two_parameter_transport_check** (theorem, D29, R09). For the explicit Boolean model, the change of a Boolean matter parameter changes the admitted state. Transport by inversion preserves the two indicated probe readings. It witnesses a populated finite comparison. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/Recovery/ModelIdentity.lean) (line 126). Transitive axiom set is `Quot.sound`, `propext`. [Exact elaborated type](../work/producer/types/AEtherFlow.Recovery.ModelIdentity.two_parameter_transport_check.json).


### Spacetime

The native export ended with tool_failure, exit -25 (SIGXFSZ). The output reached 2,000,000,000 bytes. The qualified output ceiling was 2,000,000,000 bytes per operation. Complete-module structural type and transitive axiom evidence remain open for every selected declaration in this module. Its separate kernel replay is recorded above.

**Spacetime.LorentzGeometry.mk** (constructor, D01, G01, G06–G11). The constructor takes a metric on tangent fibers, symmetry, nondegeneracy, pairing regularity, a smooth timelike orientation and compatible Lorentz frames, plus a covariant derivative with regularity, torsion-free and metric-compatibility evidence. Ordinary flat Minkowski geometry supplies an analytic example. A concrete project Lean term furnishing the whole package remains to be exhibited. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/Spacetime.lean) (line 49).

**Spacetime.orientation_is_future_timelike** (theorem, D01, G01). For a supplied LorentzGeometry and point, its orientation vector satisfies its own future-timelike predicate. The two conjuncts use the same assumed timelike self-pairing. This conclusion assumes an instance of the geometry. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/Spacetime.lean) (line 91).


### WeakField

**WeakField.StaticHierarchy.mk** (constructor, D22–D26, R01). The chart data include a domain, positive speed and length, nonnegative amplitude, potential and gradient-size bounds. Five additional fields hold propositions. A caller can assign False to a proposition field while supplying legitimate bound proofs on a singleton domain. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/WeakField.lean) (line 13). Transitive axiom set is `Classical.choice`, `Quot.sound`, `propext`. [Exact elaborated type](../work/producer/types/AEtherFlow.GRBenchmark.WeakField.StaticHierarchy.mk.json).

**WeakField.StaticHierarchy.quasiStatic** (definition, D22–D26, R01). The generated projection extracts a proposition from the hierarchy. The returned proposition still needs both a physical interpretation and a term proving it. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/WeakField.lean) (line 26). Transitive axiom set is `Classical.choice`, `Quot.sound`, `propext`. [Exact elaborated type](../work/producer/types/AEtherFlow.GRBenchmark.WeakField.StaticHierarchy.quasiStatic.json).

**WeakField.poisson_coefficient** (theorem, D22–D26, R01). Assuming c is nonzero and that the leading Einstein component has the stated value in terms of the Laplacian and density, scalar algebra gives the Poisson coefficient. Chart, source hierarchy, boundary data and differentiated estimates enter upstream. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/WeakField.lean) (line 34). Transitive axiom set is `Classical.choice`, `Quot.sound`, `propext`. [Exact elaborated type](../work/producer/types/AEtherFlow.GRBenchmark.WeakField.poisson_coefficient.json).


### ProperTime

The native export ended with tool_failure, exit -25 (SIGXFSZ). The output reached 2,000,000,000 bytes. The qualified output ceiling was 2,000,000,000 bytes per operation. Complete-module structural type and transitive axiom evidence remain open for every selected declaration in this module. Its separate kernel replay is recorded above.

**ProperTime.unequal_proper_times** (theorem, R03, F06). For positive speed c and duration T, the resting flat-clock integral is T. Two half-interval legs at signed speeds 3c/5 and −3c/5 sum to 4T/5. The neighboring endpoint and timelike lemmas give the interpretation of these piecewise paths. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/ProperTime.lean) (line 178).

**ProperTime.manifold_duration_reparameterization** (theorem, D17, R03). Given a LorentzGeometry, differentiability of the curve at the image points and the parameter, continuity of its metric speed and of the parameter derivative, and positive derivative over the interval, the two oriented duration integrals agree. The formula admits broader real inputs. Timelike histories, positive physical light speed, units and a clock law are additional conditions for measured proper time. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/ProperTime.lean) (line 118).


### EinsteinEquation

**EinsteinEquation.coefficient_ratio** (theorem, D03–D07). For nonzero real c, pi and G the normalized matter prefactor divided by the gravitational prefactor is 8 pi G / c⁴. Substituting the physical constants and the adopted length-coordinate convention gives the benchmark ratio. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/EinsteinEquation.lean) (line 11). Transitive axiom set is `Classical.choice`, `Quot.sound`, `propext`. [Exact elaborated type](../work/producer/types/AEtherFlow.GRBenchmark.EinsteinEquation.coefficient_ratio.json).

**EinsteinEquation.pointwise_field_equation** (theorem, D06–D07). For the same nonzero parameters and arbitrary real components and Λ, vanishing of the supplied bulk coefficient is equivalent to E + Λm = κS. Derivation of that coefficient and passage from interior functional stationarity to a pointwise tensor equation require the separate variational argument. [Source](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/EinsteinEquation.lean) (line 22). Transitive axiom set is `Classical.choice`, `Quot.sound`, `propext`. [Exact elaborated type](../work/producer/types/AEtherFlow.GRBenchmark.EinsteinEquation.pointwise_field_equation.json).

## Interpretation and reproduction

The accepted historical inventory records which exact declarations had a published proof or statement-only check. The JSON gives its historical entry per selected name, where present. A missing entry leaves that historical acceptance unclaimed. The current run has a separate date, actor, profile and compiled objects. No edition was promoted. [Historical proof and statement readback](../../../aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/retired-tex-source-qualification/final-current-cutover-observations-r2458.json) · [Nine edition coverage pointers](../../../../Research/manuscript-family.json)

The source-name search across the project science modules found the full Lorentz geometry as a constructor target, argument and field of other structures. The explicit `standardSignature` term realizes the pointwise Lorentz signature. The search located no concrete term that builds every differential-geometric field of `LorentzGeometry` on a populated manifold. That is a bounded repository finding. The mathematical flat-space example and the outstanding Lean instantiation have different evidential force. [Pointwise signature witness](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpaceSignature.lean) · [Full geometry interface](../../../../aether-flow-ontology/lean/AEtherFlow/GRBenchmark/Spacetime.lean)

The qualified environment verified the host binaries and dependency inventory. Each stage links its own raw observation, exit, resource figures and owner admission. With the same active binding the producer driver can resume by reopening immutable stage results. A future fresh run requires its own current admitted assignment and fresh output namespace. Run the driver in `produce` and then `audit` mode and assemble the report under that binding. [Owner API calls and type-closure reader](../work/producer/run_formal.py) · [Report assembly](../work/producer/report_formal.py)

## Review readback

The Task manager reopened the source bindings, execution and process observations, fresh outputs and elaborated type files. The independent reader rerun on LogicalScope reopened all 126 structural rows. The exact review inventory records the seven kernel invocations and the distinct outcomes for what each declaration states and assumes. [Manager inspection](evidence/formal-inspection.json) · [Original producer report](../work/producer/formal-check.md)
