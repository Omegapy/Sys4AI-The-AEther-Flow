"""Admit one independent engineering consumer for the original011 runtime gate."""
from team import *

sid, aid = 'DELIVERY-CHECK', 'G5-DELIVERY-CHECK'
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
w = v + 'work/' + aid
policy = {'version': 1, 'project': str(ROOT), 'task': TASK, 'execution': 'EXEC-LEAN-TYPST-20261010',
    'generation': 5, 'manager': 'MANAGER-G5', 'participants': {
        'MANAGER-G5': {'namespace': str((BASE / ('boards/' + sid + '/collaboration')).relative_to(ROOT)), 'subtask_id': None},
        aid: {'namespace': w + '/collaboration', 'subtask_id': sid}},
    'subtasks': {sid: {'phase': 'component', 'audience': ['MANAGER-G5', aid], 'independent_first_pass': False,
        'reviewer_first_pass': False, 'exchange_stop': 'Stop at exact engineering handoff or concrete owner defect; no speculative retries.'}},
    'bounds': {'record_bytes': 65536, 'output_bytes': 32768, 'page_items': 20}, 'topology': 'common-store-cooperative'}
pp = save('policy-G5-DELIVERY-CHECK.json', policy)
event('artifact.register', {'artifact_id': 'G5-POLICY-DELIVERY-CHECK', 'assignment_id': 'MANAGER-G5', 'source_path': pp})
selected = [artifact_ref(x) for x in ['G5-TASK-TRAVERSAL-ADOPTION', 'G5-NATIVE-DELIVERY-R2-RESULT', 'G5-NATIVE-DELIVERY-R3-STAGING', 'G5-NATIVE-R5-RESULT', 'G5-RECORDS-RESULT']]
selected += [ref(x) for x in [
    'tools/physics/build.py', 'tools/physics/native_delivery.py', 'tools/physics/native_pdf.py',
    'tools/physics/run_confined.py', 'tools/physics/source_records.py', 'tools/physics/records_v2.py',
    'tools/physics/schema/artifact-manifest-v2.json', 'tools/physics/schema/native-delivery-v1.json',
    '.agents/skills/agent-task/scripts/orchestration_state.py',
    '.agents/skills/collaborate/scripts/collaboration_task.py',
    'control_records/collaboration-installation.json',
    'control_records/physics/native-delivery-profiles/delivery-r2.json',
    'control_records/physics/native-delivery-profiles/pdf-r2b.json',
    'control_records/physics/native-profiles/initial-v1-output-interim256-r5.json',
    v + 'work/G5-NATIVE/boundary-qualification-r5.json',
    v + 'work/G5-NATIVE-DELIVERY/pdf-qualification-r2b/qualification.json',
    v + 'work/G5-NATIVE-DELIVERY/guide-round2.md',
    v + 'work/G5-NATIVE-DELIVERY/round3/measurement-a/result.json',
    v + 'work/G5-NATIVE-DELIVERY/round3/pdf-read-measurement-a/result.json']]
instructions = '''One bounded engineering validation, within original011; you are a distinct consumer, not the earlier qualification producer or any scientific solver/reviewer. Use your own fixed evidence root only. All implementation and native/PDF profiles/qualification records are read-only. The accepted Task traversal fix is installed with current collaboration pins/renewal. Measure genuine current own-binding admission and actual complete native delivery under the unchanged300000ms whole-document and128MiB retained limits. Use one context-sufficient NONSCIENTIFIC engineering Typst document, preferably the retained public runtime-compatibility engineering source with exact source preservation, declared bibliography/fonts/label inventory/composition and honest research_draft/incomplete status. Keep any known retained1997 citation punctuation explicit as an old engineering-source observation, not a new scientific/pilot acceptance or correction. You may create the minimal source/manifest/composition/review evidence needed inside your own namespace; no common-source or profile edits.

Execute the actual installed build route: qualified compile, actual label query, genuine PyMuPDF inspection/rendering of the exact candidate PDF, exact full input/output accounting and producer wall/native timing. Do not substitute a separate Typst PNG, direct/unconfined command, fake evidence leaf, qualification-only run, raised/reset deadline or another actor binding. Review every actual rendered PDF page visually, with exact PDF/page hashes and truthful observations. Return the candidate PDF and page paths promptly for optional root independent visual review. After your all-page review, use the normal promote owner for this local engineering research_draft only; no corpus/family/canonical nine-paper publication. Do not manufacture accepted scientific result/formal evidence. Preserve failed attempts and current all-page/record binding. Run no unchanged boundary qualification or broad tests; stop at the first concrete owner/interface failure and preserve actual terminal state rather than retrying unchanged.

Read complete contract and exact context/selected refs plus mandatory role/skills; acknowledge hashes by send_message and remain live in wait_agent. No product/native work until manager commits assignment.reads, then admitted collaboration checkpoint, then explicit substantive release. Complete all four collaboration checkpoints and notify actual defects. Keep every original009 solver candidate, proof body, manifest and PDF sealed; do not enter either solver work tree or follow their references from historical result metadata. No nested agents, Task/plan/index writes, Git, dependency provisioning or knowledge publication. Return immutable result.json with exact current source/qualification/admission bindings, measured timings, native terminal status, complete candidate/current draft records, all-page review and source-preservation limitations; stop writes at final handoff. Original009 six-role team and remaining full plan stay unchanged.'''
packet = save('inputs-G5-DELIVERY-CHECK.json', {'selected_inputs': selected, 'instructions': instructions,
    'authority': 'Current full-plan implementation; root explicitly authorized a distinct bounded engineering consumer to close original011 before normal009 resumption. No solver dependency exception.',
    'qualification_separation': 'Only this new own evidence root is writable; the old native/PDF qualification producer roots and all profiles are excluded.'})
baseline = {'objective': 'Validate genuine current native engineering delivery after accepted admission traversal repair, before restoring original011 and releasing dependent009.',
    'requirements': ['REQ-011', 'REQ-017', 'REQ-020', 'REQ-021', 'REQ-022', 'REQ-023'],
    'inputs': [artifact_ref('G5-POLICY-DELIVERY-CHECK'), ref(packet), artifact_ref('G5-SEQUENCING-ADOPTION')],
    'dependencies': ['RECORDS-ADMISSION', 'NATIVE-TRUST', 'PUBLICATION-INPUTS'],
    'criteria': ['Current actual consumer admission uses the installed reviewed helper and independent qualified native/PDF inputs, with measured host timing and no qualification-write overlap.',
        'One genuine declared engineering research_draft completes compile, label query and actual-PDF inspection within unchanged whole-document and retained limits; full sources, records and terminal process evidence are current.',
        'Every exact candidate PDF page is visually reviewed and a current local engineering draft is promoted through the existing owner with honest provisional status; no scientific or corpus acceptance is claimed.'],
    'category': 'generic', 'rationale': 'One accountable engineering consumer validates original011 without its qualification producer writing trusted inputs. No new scientific argument or change to original009 category/team.',
    'reads': ['SOUL.md', 'ROLE.md', 'SPECS.md', 'README.md', 'Policies', 'Roles', '.agents/skills', 'docs',
        'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA', v.rstrip('/'),
        'aether-flow-ontology', 'control_records/physics', 'control_records/collaboration-installation.json',
        'tools/physics', 'tools/runtime', 'tests/physics', '.sys4ai/physics', '.venv', 'project.json', 'document-ownership.json'],
    'writes': [w], 'protected': ['Tasks', 'Roles', 'SOUL.md', 'AGENTS.md', 'ROLE.md', 'SPECS.md', 'Policies', '.agents/skills', 'control_records', 'tools', 'tests', 'Research', 'aether-flow-ontology', '.sys4ai', '.venv', v + 'work/G5-NATIVE', v + 'work/G5-NATIVE-DELIVERY'],
    'authority': 'Current full-plan implementation and exact manager nested delegation; bounded independent engineering consumption only, no source/system edits or publication outside own evidence root.',
    'implementation_required': True, 'deliverable': 'Exact engineering candidate/current draft PDF, all-page review and immutable result.json with timings, full bindings and honest limitations.',
    'stop': 'One complete actual engineering delivery or first concrete retained owner gate; all native handles terminal and writes stopped at handoff.',
    'slots': [{'slot': 'WORKER', 'function': 'worker', 'perspective': 'Independent native delivery consumer and every-page engineering validation.', 'solver_slot': None}]}
event('subtask.define', {'subtask_id': sid, 'baseline': baseline})
reserve(sid, aid, 'WORKER', 'physics-delivery-engineer',
    'Narrow existing role covers native Typst/PDF provenance and all-page engineering validation; a distinct fixed root excludes trusted qualification writes.',
    instructions=instructions, available_slots=2)
