"""Reserve the distinct final private family promotion owner."""
from compact_g2_exact_read_fit import checked, remove_redundant_paths
from coordinate_g3 import DELEGATION, policy as current_policy, supplemental_proof_reads
from coordinate_g2 import *
from prepare_g3_family_packages import AID as PACKAGE_OWNER, SID as PACKAGE_STAGE
from prepare_g3_native_builds import HEALTH
from family_technical_scope_g3 import EVIDENCE as TECHNICAL_GROUP_EVIDENCE, compact_family_technical

sys.path.insert(0, str(Path.cwd() / 'tools/physics'))
import edition_records as ed
import edition_review as review
import records_v2 as legacy


SID, AID = 'FAMILY-PRIVATE-PROMOTION', 'family-private-promoter'
REVIEW_STAGE = 'FAMILY-INDEPENDENT-REVIEW'
roster_file, technical_path = sys.argv[1:]
task = current()
state = task['orchestration']
binding = {'task_path': str(TASK_PATH), 'assignment': MANAGER, 'actor': ACTOR,
           'execution': EXECUTION, 'generation': GENERATION}
ledger = review._Ledger(binding)
assert ledger.task == task
technical = ref(checked(technical_path, ledger.reads))
grants = ed._read_ref(technical, ledger.reads)
handoff = ref(HERE / 'g3-family-promotion-readiness/handoff.json')
gate = ed._read_ref(handoff, ledger.reads)
rows = gate['rows']
assert tuple(item['work_id'] for item in rows) == tuple(legacy.FAMILY_OUTPUTS)
assert [(row['work_id'], row['package']) for row in grants['rows']] == [(row['work_id'], row['package']) for row in rows]

verified = ledger.state('verified_current', REVIEW_STAGE, task, Path.cwd(), ledger.folder)
assert verified['acceptance_id'] == gate['acceptance_id']
assert all(row['criteria'] in verified['inspection'] for row in rows)
stage = state['subtasks'][REVIEW_STAGE]
assert PACKAGE_STAGE in stage['baseline']['dependencies']
candidate_ids = ledger.state('candidate_set', REVIEW_STAGE, task, Path.cwd(), ledger.folder)
review_ids = ledger.state('review_set', REVIEW_STAGE, candidate_ids, Path.cwd(), ledger.folder)
assert len(candidate_ids) == len(review_ids) == 2


def review_scopes(original):
    selected = ed.read_record(original, 'review', ledger.reads)
    owner = state['assignments'][selected['reviewer']['assignment']]
    assert owner['state'] == 'completed' and owner['observations'] and original['path'] in {
        item['path'] for item in owner['observations'][-1]['changes']}
    folder = checked(str(Path(original['path']).parent), ledger.reads)
    assert all(Path(selected[key]['path']).is_relative_to(folder)
               for key in ('coverage', 'findings', 'corrections_rechecked', 'note'))
    for entry in folder.rglob('*'):
        assert not entry.is_symlink()
        if entry.is_file():
            assert entry.stat().st_nlink == 1
    marker = selected['context_isolation']
    dispatch = ed._read_ref(marker, ledger.reads)
    assert dispatch['reviewer'] == selected['reviewer'] and dispatch['package'] == selected['package']
    return [folder.as_posix(), selected['admission']['path'], marker['path'], dispatch['roster']['path']]


scope = worker_area(AID)
exact_reads = [str(Path(handoff['path']).parent)]
technical_reads = []
for identifier in candidate_ids + review_ids:
    row = state['candidates'].get(identifier) or state['reviews'][identifier]
    member = state['assignments'][row['assignment_id']]
    key = row.get('artifact_id') or row['findings']
    original, _ = ledger.artifact_source(key, member)
    roster = review._bound_family_roster(ledger, member, stage)
    items = ed._read_ref(original, ledger.reads)
    assert roster == items['roster'] and len(items['rows']) == 9
    exact_reads.extend((roster['path'], original['path'], artifact(key)['path']))
    for part in items['rows']:
        exact_reads.extend(review_scopes(part['review']))

for row, source in zip(rows, grants['rows'], strict=True):
    index = row['position']
    assert artifact(f'g3-family-internal-approval-{index:02d}')['sha256'] == row['approval']['sha256']
    original = ed.read_record(row['candidate'], 'edition_candidate', ledger.reads)
    expected_builder = worker_area(original['owner']['assignment'])
    package = Path(row['package']['path']).parent
    assert package == worker_area(PACKAGE_OWNER) / 'review-packages' / row['candidate']['sha256']
    assert Path(row['manifest']['path']).is_relative_to(expected_builder)
    assert Path(row['candidate']['path']).is_relative_to(expected_builder)
    exact_reads.extend((str(Path(row['manifest']['path']).parent), str(Path(row['candidate']['path']).parent),
                        str(package)))
    technical_reads.extend(source['technical_read_grants'])
    exact_reads.extend(review_scopes(row['layout']))
ledger.unchanged()
manager_reads = [*ledger.reads, *supplemental_proof_reads()]
group_evidence = None
ungrouped = len(set(technical_reads))
technical_reads = compact_family_technical(technical_reads, state, withheld=exact_reads)
if len(technical_reads) < ungrouped:
    group_evidence = ref(TECHNICAL_GROUP_EVIDENCE)
exact_reads.extend(technical_reads)
assert all(checked(path, manager_reads).exists() for path in exact_reads)

plan = DELEGATION['approved_plan']
step, = [row for row in read(plan['path'])['tasks'] if row['task_id'] == 'TASK-023']
review_step, = [row for row in read(plan['path'])['tasks'] if row['task_id'] == 'TASK-022']
review_index = 'Verification/aether-human-readable-workflow/family/reviews/current-evidence.json'
delivery_index = 'Verification/aether-human-readable-workflow/family/final-delivery/current-evidence.json'
assert str(Path(review_index).parent) in review_step['target_artifacts']
assert str(Path(delivery_index).parent) in step['target_artifacts']
delivery_indexes = [review_index, delivery_index]
assert all(not Path(path).exists() and not any(part.is_symlink() for part in (Path(path),*Path(path).parents))
           for path in delivery_indexes)
board_ref = current_policy(SID, {AID: scope}, 'integration',
                   'Return the nine exact private acceptances and original native responses, or the first unresolved owner condition.')
inputs = [plan, board_ref, handoff, technical, ref(HERE / 'operate_g2_family_promotion.py'),
          ref(HERE/'index_g2_family_promotion_evidence.py'),
          *[row[key] for row in rows for key in ('manifest', 'candidate', 'package', 'layout', 'packet', 'approval')]]
reads = remove_redundant_paths([
    'AGENTS.md', 'SOUL.md', 'ROLE.md', 'SPECS.md', 'README.md', 'project.json',
    'Policies/physics-research.md', 'Policies/physics-publication.md',
    'Roles/physics-delivery-engineer', '.agents/skills/task', '.agents/skills/agent-task',
    '.agents/skills/collaborate', '.agents/skills/communication/SKILL.md',
    'docs/physics-builds-and-recovery.md', 'docs/physics-workflow.md', 'tools/physics',
    'control_records/physics', '.sys4ai/physics/runtime',
    str(TASK_PATH), str(scope), str(HERE / 'g3-boards' / SID / 'collaboration'),
    *[item['path'] for item in inputs], *exact_reads,
])
baseline = {
    'objective': step['action'], 'requirements': ['PLAN-20261115-1065D00E r2 / TASK-023', *step['requirement_ids']],
    'inputs': inputs, 'dependencies': [REVIEW_STAGE], 'criteria': step['acceptance_criteria'],
    'category': 'generic', 'rationale': 'The installed owner separately promotes each exact complete work after the two firsts, paired fidelity, all-page observation and manager decision.',
    'reads': [*reads, *delivery_indexes], 'writes': [str(scope), *delivery_indexes],
    'protected': ['Tasks', 'Roles', 'TRDs', 'Implementation_Plans', 'MEMORY', 'Research', 'aether-flow-ontology',
                  'control_records', 'tools/physics', '.agents/skills', 'Policies', 'README.md'],
    'authority': 'Use the qualified installed promote CLI with the exact approved per-work inputs. Write its private promotion scope and the two exact expected-absent Plan evidence index files.',
    'implementation_required': True,
    'deliverable': 'Nine actual versioned private accepted editions and original native promotion readbacks in approved work order.',
    'stop': 'Return all nine exact successful receipts or preserve the first actual owner refusal and completed earlier outputs.',
    'slots': [{'slot': 'promoter', 'function': 'worker', 'solver_slot': None,
               'perspective': 'Independent private delivery owner for the complete selected family'}],
}
if SID not in current()['orchestration']['subtasks']:
    event('subtask.define', 'g3-family-private-promotion-defined', {'subtask_id': SID, 'baseline': baseline},
          'Defined one distinct private promotion owner for all nine reviewed work versions.',
          'Reserve the current owner before any private accepted output.', [handoff['path']])
else:
    assert current()['orchestration']['subtasks'][SID]['baseline'] == baseline
fit = {key: baseline[key] for key in ('objective', 'writes', 'deliverable', 'authority', 'stop', 'rationale')}
fit.update(reads=[*reads, baseline_ref(SID)['path']],
           capabilities=['Current private promotion with exact reconstruction, fidelity and page evidence'],
           tools=['exec_command', 'send_message'], skills=['collaborate', 'communication'],
           risk='Keep the full approved local family separate from the later canonical pointer and alias writes.')
assert len(fit['reads']) <= 500
reserve(SID, AID, 'promoter', 'physics-delivery-engineer', fit, roster_file,
        health_path=HEALTH)
print(json.dumps({'assignment': AID, 'subtask': SID, 'handoff': handoff,
                  'read_scopes': len(fit['reads']), 'technical_groups': group_evidence}), flush=True)
