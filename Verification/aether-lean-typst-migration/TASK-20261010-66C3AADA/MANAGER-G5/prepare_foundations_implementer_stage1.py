"""Prepare the first distinct Foundations implementer; no Task event or native launch."""
from team import *
import datetime
import sqlite3
import tomllib
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner


def keep(name, value):
    p = BASE / name
    with p.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(p)


def read(reference):
    assert ref(reference['path']) == reference
    return json.loads((ROOT / reference['path']).read_bytes())


def overlap(left, right):
    return left == right or left.startswith(right.rstrip('/') + '/') or right.startswith(left.rstrip('/') + '/')


def unique(references):
    values = {}
    for rr in references:
        assert set(rr) == {'path', 'sha256'}
        assert rr['path'] not in values or values[rr['path']] == rr
        values[rr['path']] = rr
    return list(values.values())


s = state()
initial_task_ref = ref(TASKDIR / 'task.json')
o = s['orchestration']
assert s['revision'] == 1422 and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
aid = 'G5-FOUNDATIONS-IMPL'
assert aid not in o['assignments']
st = o['subtasks']['FOUNDATIONS']
baseline = st['baseline']
assert st['round'] == 3 and st['digest'] == '474c9923906f3d65f21695fd9f4d616c4b9d40e2f0d24b82ed21542c900df111'
assert len(baseline['criteria']) == 3 and len(baseline['slots']) == 6
assert baseline['category'] == 'extra-complex'
owner.verified_current(o, 'FOUNDATIONS-TARGETS', s, ROOT, TASKDIR)
acceptance_id = 'G5-ACCEPTANCE-FOUNDATIONS-R3'
sy = owner.acceptance_current(o, acceptance_id, s, ROOT, TASKDIR)
assert sy['synthesis_id'] == 'G5-SYNTHESIS-FOUNDATIONS-R3'
assert sy['assignment_id'] == 'G5-FOUNDATIONS-SEN'
for other in ['G5-FOUNDATIONS-A', 'G5-FOUNDATIONS-B', 'G5-FOUNDATIONS-RA',
              'G5-FOUNDATIONS-RB', 'G5-FOUNDATIONS-SEN', 'G5-FOUNDATIONS-TARGETS']:
    assert o['assignments'][other]['state'] == 'completed'

integration_ref = ref(BASE / 'foundations-target-r1-canonical-integration.json')
assert integration_ref['sha256'] == 'c5c7d1d8344cb8bc4e77492fca80da8d27836c825c82184c66f15fc6956078e6'
integration_terminal = ref(BASE / 'foundations-target-r1-canonical-integration-terminal.json')
terminal = read(integration_terminal)
assert terminal['actual_outer']['exit_code'] == 0 and terminal['integration'] == integration_ref
assert terminal['committed_revisions'] == [1418, 1419, 1420, 1421, 1422]
adoption_ref = ref(BASE / 'foundations-target-r1-manager-adoption.json')
assert adoption_ref['sha256'] == '8a6bec7a7b8be198468934a5ba3ca66c61fe42a9e486e4e7ac8a755ad89a5ffb'
adoption = read(adoption_ref)
canonical_adoption = artifact_ref('G5-FOUNDATIONS-TARGETS-R1-ADOPTION')
assert canonical_adoption['sha256'] == adoption_ref['sha256']
assert (ROOT / canonical_adoption['path']).read_bytes() == (ROOT / adoption_ref['path']).read_bytes()
synthesis_ref = artifact_ref(sy['artifact_id'])
assert synthesis_ref['sha256'] == '22f44c8cf83fbdb5081ced7c3ce6866ed90cf5a1dfab77161118151e8a33d59d'
sv = read(synthesis_ref)

catalog_execution = ref(BASE / 'foundations-impl-r3-first-stage-role-catalog-execution.json')
crun = read(catalog_execution)
assert crun['returncode'] == 0 and crun['stderr'] == ''
catalog = json.loads(crun['stdout'])
assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
catalog_ref = keep('foundations-impl-r3-first-stage-role-catalog.json', catalog)
chosen = next(x for x in catalog['valid_roles'] if x['name'] == 'physics-mathematics-researcher')
role = {'name': chosen['name'], 'agents_path': chosen['agents_file'],
        'role_path': chosen['role_file'], 'agents_sha256': chosen['agents_sha256'],
        'role_sha256': chosen['role_sha256'], 'catalog': catalog_ref}
for path, key in [('agents_path', 'agents_sha256'), ('role_path', 'role_sha256')]:
    assert ref(role[path])['sha256'] == role[key]

con = sqlite3.connect('file:/Users/alex.omegapy/.codex/state_5.sqlite?mode=ro', uri=True)
con.row_factory = sqlite3.Row
rows = [dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?', (i,)).fetchone())
        for i in ['01a12668-55c4-7ab3-a040-31cc870dd8b3', '01a12735-fd3b-72c0-9878-0ae247bda68b']]
con.close()
assert all(x['model'] == 'gpt-6-astra' and x['reasoning_effort'] == 'xhigh' for x in rows)
parent = json.loads(rows[1]['source'])['subagent']['thread_spawn']
assert parent['parent_thread_id'] == rows[0]['id'] and parent['agent_path'] == '/root/migration_manager_g5'
cfg = pathlib.Path('/Users/alex.omegapy/.codex/config.toml')
raw = cfg.read_bytes()
config = tomllib.loads(raw.decode())
agents = config.get('agents', {})
assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v, dict) and v.get('config_file') for v in agents.values())
assert not (ROOT / '.codex/config.toml').exists()
settings_ref = keep('foundations-impl-r3-first-stage-inheritance.json', {
    'observed_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'parent_rows': rows, 'model': 'gpt-6-astra', 'effort': 'xhigh',
    'config_sha256': hashlib.sha256(raw).hexdigest(), 'subagent_overrides': False,
    'global_default_historical_context_only': {'model': config.get('model'), 'effort': config.get('model_reasoning_effort')},
    'native_contract': 'The current native spawn_agent full-history fork inherits the parent model and reasoning effort and rejects override arguments. Use fork_turns=all and omit both overrides. Observe the actual new child before substantive release.',
    'independence': 'First dedicated implementer, distinct from manager, original solvers, mapped reviewers, senior and target owner. The current accepted candidates/reviews are authorized context; no initial-solver isolation claim.'})

work = 'Verification/aether-lean-typst-migration/' + TASK + '/work/' + aid
homes = ['aether-flow-ontology/lean/AEtherFlow/Recovery/LogicalScope.lean',
         'aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpaceDecomposition.lean']
writes = homes + [work]
assert all(p in baseline['writes'] for p in writes)
all_homes = [p for p in baseline['writes'] if p != work]
assert len(all_homes) == 15 and all(not (ROOT / p).exists() and not (ROOT / p).is_symlink() for p in all_homes)
assert not (ROOT / work).exists()
protected = list(dict.fromkeys([*baseline['protected'], *[p for p in all_homes if p not in homes]]))
decisions = []
operative = []
for decision in adoption['decisions']:
    assert len(decision['trusted_closure']) == decision['trusted_closure_refs']
    for rr in decision['trusted_closure']:
        assert not any(overlap(rr['path'], w) for w in writes)
    operative.extend(decision['trusted_closure'])
    decisions.append({k: v for k, v in decision.items() if k != 'trusted_closure'})
assert [(d['component'], d['declaration_kind']) for d in decisions] == [
    ('logic', 'theorem'), ('logic', 'mixed_statement'), ('decomposition', 'theorem')]
operative = unique(operative)
scope_ref = keep('foundations-impl-r3-first-stage-scope.json', {
    'writes': writes, 'all_original_homes': all_homes,
    'absence_preimages': [{'path': p, 'exists': False, 'symlink': False} for p in all_homes],
    'new_own_evidence_root_absent': work, 'protected': protected,
    'target_adoption': adoption_ref, 'operative_union': operative,
    'operative_union_count': len(operative), 'write_overlaps': [],
    'integrity_attribution': 'Full graph hashes were checked in actual manager adoption and preparation inspection. This new check proves exact recorded graph exclusion against the actual first-stage grant; selected direct inputs are rehashed below. The implementer must check current operative hashes before use. No repeated strict reader or native invocation is claimed.',
    'stage': 'First Logic and Decomposition positive implementation; other original homes remain protected and outstanding, not abandoned.'})

original_instructions = ref(BASE / 'foundations-implementer-round3-conditional-instructions.md')
assert original_instructions['sha256'] == '8b88ef03b0299ebec0caa37141d522cf8eb957ec4f340707a94eb36ddd4822bd'
stage_text = '''# First Foundations implementation stage: Logic and Decomposition

The current accepted R3 synthesis and genuinely verified independent target preparation authorize preparation of this first distinct implementer assignment. Initial launch authorizes required reading and an own-root read acknowledgement only. Wait for its canonical read commitment, current public admission and actual checkpoint-content inspection, then a NEW manager substantive release before source changes or native production. These stage-specific instructions take precedence over the broad conditional sequencing below while retaining its complete scope and original three criteria.

The exact first-stage write set is the two canonical Lean homes in scope.json plus the fixed G5-FOUNDATIONS-IMPL evidence root. All other thirteen original canonical homes, Research, target-owner evidence, policies, runtime/tooling and accepted projector sources are protected. Later original work remains pending through the same implementer and supported stopped-owner material transitions; this is no blanket deferral or original015 completion.

Implement the eight selected Logic theorems and four unchanged Logic definitions, and the four selected Decomposition theorems, with exact independent types, namespaces, parameters and definition bodies. Use the selected donor arguments/proofs as attributable implementation input, while preserving the independently fixed statements. All twelve template sorry theorem bodies are unaccepted carriers; never import or invoke them as proof support. Any concrete proof-support, reader or source mismatch must be preserved with its exact individual obligation, not weakened or silently repaired in protected tools/targets.

Use Logic's eight-theorem target for theorem acceptance. Its separate MIXED STATEMENT target contains the four definitions plus the same eight theorem entries solely as permitted theorem-body comparison context for the complete integrated export. Use that mixed target for definition statement locators; never pass it as a theorem-proof record. Definition bodies and every other imported/nonselected row remain protected. Decomposition uses its separate four-theorem target. The original definition-only worker proposal is historical and superseded only for this manager-approved consumer packaging.

Produce actual current confined compile, COMPLETE export and kernel replay for each changed canonical module. Perform full typed/source/dependency/environment and permitted-axiom checks against the supplied approved records. Exact additional_imports and full source closure remain mandatory. Reuse unchanged independently qualified model/witness support only with actual current applicability, clearly separating it from your new operations. The Boolean witness does not prove a physical model; the two-dimensional projector witness supports only the dimension-free ordered bilinear algebra. No native cap, line limit, schema or guard change is authorized.

Prepare the stage's editable native Typst evidence draft within your own root, faithfully presenting the implemented Logic/Decomposition results, retained arguments and exact remaining eleven-component obligations. Perform genuine current native PDF production, every-page review, local research-draft promotion and freshness for that stage handoff. Preserve the accepted senior 22-page exposition as prior proposal evidence; do not relabel it as your new delivery or install the four canonical Typst homes in this phase. The full canonical Foundations exposition remains a later original obligation.

Return an immutable first-stage positive handoff, with complete actual source/declaration mappings, current operation/strict-reader outcomes, preservation and individual unresolved items, and all external writer/helper terminals; then stop. Do not author independent scientific/nonvacuity acceptance leaves or claim integrated formal acceptance. The same distinct original reviewers/senior will inspect the actual stopped result before a same-implementer acceptance continuation. Only after real acceptance can the independent target owner produce its own support compilations from exact canonical predecessors for later stages. Your fixed evidence-root grant prevents your earlier objects becoming trusted imports while that root remains writable.

Required reads distinguish fresh complete source/contract/decision reading, attributable exact retained reading and bounded metadata/provenance checks. Read the full current selected proposal, selected implementer contract, premise addendum, material/declaration dispositions, first-stage donor sources, current registry/component/dependency duties, actual approved target/model/question records and installed producer/reader interfaces needed for this phase. Bind all exact references; expand other source/claim slices when actually used. Do not dump whole Task assignments, native receipts, global memory or unrelated histories. A hash check is not a semantic read, and no saved result is an unperformed current invocation. Keep the four collaboration checkpoints and the existing selected policy. No nested agents, ledger writes, Git, external distribution or shared memory/ontology publication.

The full retained conditional contract follows unchanged, with this explicit stage precedence and no weakening of original duties.

'''
ip = BASE / 'foundations-implementer-round3-stage1-instructions.md'
with ip.open('x') as f:
    f.write(stage_text)
    f.write((ROOT / original_instructions['path']).read_text())
instruction_ref = ref(ip)

extra = [synthesis_ref, sv['selected_proposal'], sv['selected_implementer_contract'],
         sv['target_premise_addendum'], sv['contribution_and_disposition_index'],
         sv['declaration_map'], sv['material_dispositions'],
         ref(BASE / 'foundations-round3-senior-material-context.json'),
         adoption_ref, integration_ref, integration_terminal, scope_ref,
         adoption['staged_predecessors'], adoption['manager_inspection'],
         ref(BASE / 'foundations-target-r1-mixed-statement-disposition.json'),
         artifact_ref('G5-FOUNDATIONS-TARGETS-R1-RESULT'),
         original_instructions, instruction_ref, settings_ref]
target_result = read(artifact_ref('G5-FOUNDATIONS-TARGETS-R1-RESULT'))
extra += [target_result['registry'], target_result['registry_applicability'], target_result['eligible_assembly']]
for decision in decisions:
    extra += [v for v in decision.values() if isinstance(v, dict) and set(v) == {'path', 'sha256'}]
extra = unique(extra)
for rr in [*baseline['inputs'], *extra]:
    assert ref(rr['path']) == rr
snapshot = BASE / 'foundations-impl-r3-construction-task-r1422.json'
with snapshot.open('xb') as stream:
    stream.write((TASKDIR / 'task.json').read_bytes())
assert ref(snapshot)['sha256'] == initial_task_ref['sha256']

contract = {
    'task_id': TASK, 'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5,
    'assignment_id': aid, 'subtask': 'FOUNDATIONS', 'slot': 'IMPL', 'function': 'implementer',
    'round': 3, 'role': role, 'baseline': baseline_ref('FOUNDATIONS'),
    'inputs': baseline['inputs'], 'additional_context': extra,
    'accepted_proposal': synthesis_ref, 'acceptance_id': acceptance_id,
    'construction_snapshot': ref(snapshot), 'construction_revision': 1422,
    'construction_is_not_current_lease': True,
    'objective': baseline['objective'], 'criteria': baseline['criteria'],
    'stage': 'First integrated Logic and Decomposition positive handoff, before independent review and formal acceptance.',
    'reads': baseline['reads'], 'writes': writes, 'protected': protected,
    'scope': scope_ref, 'approved_targets': decisions,
    'instructions': instruction_ref,
    'required_reads': ['SOUL.md', role['agents_path'], role['role_path'], 'SPECS.md',
        'Policies/physics-research.md', 'Policies/physics-publication.md',
        '.agents/skills/communication/SKILL.md', '.agents/skills/communication-physics-writing/SKILL.md',
        '.agents/skills/communication-physics-writing/references/lean-typst-publication.md',
        '.agents/skills/collaborate/SKILL.md'],
    'deliverable': 'Immutable first-stage positive source/native/typed and all-page draft handoff, exact mappings and remaining individual obligations, complete preservation and actual stopped helper/writer evidence.',
    'stop': 'Actual first-stage positive handoff and stopped jobs/writes, before independent integrated scientific/nonvacuity leaves and formal acceptance. Any concrete source/target/resource defect remains explicit; no silent weakening or broader writes.',
    'full_scope_preserved': 'All 33 requirements, 34 units, nine papers, six original logical Foundations functions, 11 components, 15 intended source homes and all 63/41/21 duties remain. Original015 remains active.'}
contract_ref = keep('contract-G5-FOUNDATIONS-IMPL-round3-stage1.json', contract)
fit = {
    'objective': contract['stage'],
    'capabilities': ['Exact mathematical-physics formal implementation', 'Complete current native and typed evidence', 'Source-faithful scoped scientific exposition'],
    'reads': baseline['reads'], 'writes': writes, 'deliverable': contract['deliverable'],
    'tools': ['exec_command', 'view_image'],
    'skills': ['communication', 'communication-physics-writing', 'collaborate'],
    'authority': 'First separate implementer for the exact accepted Foundations R3 proposal under original full-plan implementation; only current closed stage grant. Manager alone owns canonical Task and final acceptance.',
    'risk': 'Changed mathematical meaning, imported placeholder support, stale operative authority, overclaiming physical or formal acceptance, or broader source writes.',
    'stop': contract['stop'],
    'rationale': 'The current physics-mathematics-researcher pair explicitly supports rigorous exact formal correspondence and Lean/Typst implementation in this scientific scope. General project-sub-agent is broader; delivery-only engineer does not cover the proof work. Manager read the complete selected pair in aec1e7. No role capability or authority expansion.'}
prepared = keep('foundations-impl-r3-stage1-prepared.json', {
    'task_revision': 1422, 'contract': contract_ref, 'role': role, 'fit': fit,
    'context': unique([baseline_ref('FOUNDATIONS'), *baseline['inputs'], *extra, contract_ref]),
    'settings_evidence': settings_ref, 'catalog_execution': catalog_execution,
    'scope': scope_ref, 'instructions': instruction_ref,
    'reservation_status': 'Unperformed. Fresh actual root-inclusive capacity observation and current-role/settings checks precede the supported first reservation. No native child exists yet.',
    'native_settings_mode': copy.deepcopy(o['settings']),
    'source': ref(__file__)})
assert ref(TASKDIR / 'task.json') == initial_task_ref and state() == s
print(json.dumps({'prepared': prepared, 'contract': contract_ref, 'instructions': instruction_ref,
                  'scope': scope_ref, 'writes': writes, 'operative_union_count': len(operative)}), flush=True)
