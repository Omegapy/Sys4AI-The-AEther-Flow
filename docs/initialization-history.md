# Initialization history

Reference file, read on demand. It holds initializer edition history, rules
tied to numbered editions and past handoff observations, moved unchanged out of
the startup files. Current requirements are in the
[local runtime guide](sys4ai-runtime.md#project-configuration-and-setup-rules); current
numbered-edition rules are in the [initializer skill](../.agents/skills/init-new-project/SKILL.md).

## From SPECS.md, section "Python environment"

No target-local `.venv` was present at this governance handoff.

## From SPECS.md, section "Governance setup"

Setup contracts `governance-starter-v4` and `governance-starter-v5` adopt complete trio when no existing root license markers are present.
It preserves existing licensing as whole, records original and observed marker hashes separately and skips missing companions.

## From SPECS.md, section "Project memory runtime"

Setup edition v6 selects empty capability, defaults automatic capture on and binds destination Director to its local governance.
It records copied, specialized or preserved assets and reports setting with opt-out after completion.
Existing choices and v1-v5 receipt editions retain their original adoption evidence.

## From SPECS.md, section "Learning capability"

Initializer edition v7 adds complete `what-did-you-learn` skill and `reference-assets/LEARNING-depo/` resources.
Memory remains supported for v5-v8 and automatic capture for v6-v8.

## From SPECS.md, section "Ontology starter and initialization v8"

Initializer 10.0.0 introduced the `governance-starter-v8` ontology assets.
Ontology starter assets edition: `governance-starter-v8`.

## From SPECS.md, section "Project Knowledge Explorer and initialization v13"

Edition `governance-starter-v13` includes read-only Project Knowledge Explorer and its static capability inventory.

## From SPECS.md, section "Shared Project app and initialization v14"

Initializer `governance-starter-v14` adds neutral app content, static setup guidance and `Launch Project.command` with recorded executable mode 0755.
