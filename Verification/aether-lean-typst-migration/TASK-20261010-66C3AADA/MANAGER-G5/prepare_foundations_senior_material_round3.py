"""Conditional evidence assembly after both actual mapped reviews are registered.

No Task mutation, native operation, assignment or worker wake.
"""
from team import *
import datetime

sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner

s = state()
construction_task_ref = ref(TASKDIR / 'task.json')
assert json.loads((TASKDIR / 'task.json').read_bytes()) == s
o = s['orchestration']
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
assert o['stage'] == 'active' and s['status'] == 'open'
st = owner.current_subtask(o, 'FOUNDATIONS', s, ROOT, TASKDIR)
assert st['round'] == 3 and len(st['baseline']['slots']) == 6
assert len(st['baseline']['criteria']) == 3
cids = owner.candidate_set(o, 'FOUNDATIONS', s, ROOT, TASKDIR)
assert set(cids) == {'G5-CANDIDATE-FOUNDATIONS-A-R3', 'G5-CANDIDATE-FOUNDATIONS-B-R3'}
assert set(owner.review_set(o, 'FOUNDATIONS', cids, ROOT, TASKDIR)) == {
    'G5-REVIEW-FOUNDATIONS-A-R3', 'G5-REVIEW-FOUNDATIONS-B-R3'}
for aid in ('G5-FOUNDATIONS-A', 'G5-FOUNDATIONS-B', 'G5-FOUNDATIONS-RA', 'G5-FOUNDATIONS-RB'):
    a = o['assignments'][aid]
    assert a['state'] == 'completed' and a['round'] == 3 and a['baseline'] == st['digest']

evidence = {}
def keep(r):
    r = {k: r[k] for k in ('path', 'sha256')}
    assert ref(r['path']) == r
    prior = evidence.get(r['path'])
    assert prior is None or prior == r
    evidence[r['path']] = r
    return r

def local(name):
    return keep(ref(BASE / name))

manifest_ref = local('foundations-reviewer-final-inspections-round3.json')
manifest = json.loads((ROOT / manifest_ref['path']).read_bytes())
assert manifest['full_manager_inspection_complete'] is True
assert manifest['candidate_contents_held_through_both_reviewer_launches'] is True
assert manifest['baseline'] == st['digest']
candidates = {x: keep(artifact_ref('G5-FOUNDATIONS-' + x + '-R3-CANDIDATE')) for x in 'AB'}
reviews = {x: keep(artifact_ref('G5-FOUNDATIONS-R' + x + '-R3-REVIEW')) for x in 'AB'}
for slot, letter in (('RA', 'A'), ('RB', 'B')):
    row = manifest['reviewers'][slot]
    assert row['outcome'] == 'passed'
    assert row['candidate_id'] == 'G5-CANDIDATE-FOUNDATIONS-' + letter + '-R3'
    own = keep(row['source'])
    assert own['sha256'] == reviews[letter]['sha256']
    assert (ROOT / own['path']).read_bytes() == (ROOT / reviews[letter]['path']).read_bytes()
    for key in ('inspection', 'terminal_observation'):
        keep(row[key])
    inspection = json.loads((ROOT / row['inspection']['path']).read_bytes())
    assert inspection['source'] == own and inspection['outcome'] == 'passed'
    assert inspection['criteria_count'] == 3
    assert inspection['final_writer_terminal_confirmed'] and inspection['owned_processes_stopped']

names = [
    'foundations-first-assessment-barrier-round3.json',
    'foundations-round3-candidate-inspection.json',
    'foundations-round3-private-scientific-comparison-v1.json',
    'foundations-round3-private-manual-read-addendum.json',
    'foundations-round3-senior-interface-distinctions.json',
    'foundations-round3-senior-admissibility-interface-addendum.json',
    'foundations-round3-private-row-inspection/result.json',
    'foundations-round3-private-page-inspection/visual-observation.json',
    'pause-r1032-operational-read-disclosure.json',
    'foundations-RB-round3-administrative-memory-disposition.json',
    'foundations-RA-round3-native-terminal-observation.json',
    'foundations-RB-round3-review-page-inspection.json',
]
for name in names:
    local(name)
barrier_ref = ref(BASE / names[0])
barrier = json.loads((ROOT / barrier_ref['path']).read_bytes())
assert barrier['status'] == 'both_current_immutable_first_assessments_preserved'
assert barrier['baseline'] == st['digest'] and barrier['round'] == 3
for row in barrier['reviewers']:
    keep(row['first_assessment'])
keep(barrier['current_disclosure'])
keep(barrier['current_disposition'])
ra = TASKDIR / 'artifacts/orchestration/work/G5-FOUNDATIONS-RA/round3'
rb = TASKDIR / 'artifacts/orchestration/work/G5-FOUNDATIONS-RB/round3'
for p in (ra / 'final-attribution-addendum.json', ra / 'export-line-applicability.json',
          rb / 'export-line-bound-measurement.json', rb / 'structural-followup-result.json'):
    keep(ref(p))
historical_context_ref = local('corpus-current-senior-context-round4.json')
historical = json.loads((ROOT / historical_context_ref['path']).read_bytes())['historical_incidents']
for incident in historical:
    for r in incident['evidence']:
        keep(r)

out = {
    'kind': 'current_foundations_senior_material_context',
    'round': 3, 'baseline': st['digest'],
    'source_task_revision': s['revision'], 'source_task_observation': construction_task_ref,
    'source_identity_scope': 'Historical construction observation only; the senior must obtain its own genuine current admission after reservation and receipt.',
    'candidates': candidates, 'reviews': reviews,
    'first_assessment_barrier': barrier_ref,
    'candidate_contents_held_through_both_reviewer_launches': True,
    'current_final_inspections': manifest_ref,
    'historical_corpus_incidents': historical,
    'historical_corpus_context_source': historical_context_ref,
    'all_material_findings_and_disclosures_included': True,
    'material_refs': list(evidence.values()),
    'disposition_duties': [
        'Select a coherent one-home mathematical and publication proposal from both complete candidates; identify each retained contribution, justified omission and all63/41/21 duties plus134 source qualifications.',
        'Preserve state-dependent versus fixed geometry/model distinctions, T2/second-countable requirements, separate equations/data/domain and actual model nonemptiness. No interchangeable full-GR-model witness claim follows from compilation.',
        'Preserve parameter-dependent admissibility when composing abstract state/measurement correspondence and transported models. An actual equivalence and two-sided admissibility/measurement hypotheses remain; no source-to-GR recovery is inferred.',
        'Retain actual manifold tangent fibers and chain-rule assumptions, inverse-clock existence/regularity, frame/orientation/tensor bridges and each individual unresolved source/proof/definition/model/library obligation.',
        'Disposition all actual successful complete exports, memory refusals and eight combined candidate-specific raw-reader applicability refusals by exact source/module. Native success is not a passing full reader/independent-target/model/integrated acceptance chain. Keep2,000,000,000 decimal total output,4GiB memory,8MiB raw line and separate128MiB PDF protections; no cap increase or filtered substitute is authorized.',
        'Preserve every original failed attempt and reviewer caller/protocol correction separately from successful current evidence. Reuse exact qualified execution and common G5 Research observations only for actual unchanged coverage; historical Task observations do not grant current senior authority.',
        'Retain the early manager compiler-fragment exposure, three distinct historical Corpus exposure chains and current RB administrative-memory disclosure/disposition with actual unknown truncated content. Preserve both immutable current first assessments and RA historical wording addendum; no pristine-context claim.',
        'Return the finite distinct-implementer contract and genuine current all-page native research draft/freshness/terminal evidence. Senior selection is not target approval, implementation, new formalized_checked credit or completion of original015 or the33/34/nine-paper migration.'
    ],
    'manager_inspection_limits': 'The exact prior records distinguish full source reads, selected qualification semantic fields, row identity, contact-sheet candidate pages and original-detail reviewer pages. Do not inflate any into unperformed full native validation or manual reread of every repeated quotation.',
    'authority': 'Evidence assembly only. No assignment, launch, release, target approval or canonical mutation.',
    'created_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'preparer': ref(pathlib.Path(__file__)),
}
assert state()['revision'] == s['revision']
assert ref(TASKDIR / 'task.json') == construction_task_ref
p = BASE / 'foundations-round3-senior-material-context.json'
with p.open('x') as f:
    json.dump(out, f, indent=2)
    f.write('\n')
print(json.dumps({'context': ref(p), 'references': len(evidence), 'task_revision': s['revision']}))
