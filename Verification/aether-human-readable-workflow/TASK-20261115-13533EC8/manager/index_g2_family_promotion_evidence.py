"""Index attributed current review and private delivery evidence at the approved routes."""
from stat import S_IMODE
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()/'tools/physics'))
import edition_delivery as builds
import edition_records as ed
import edition_review as review
import native_delivery as native
import records_v2 as legacy
from source_records import ROOT


FOLDER = 'Verification/aether-human-readable-workflow/family'
REVIEW_PATH = f'{FOLDER}/reviews/current-evidence.json'
DELIVERY_PATH = f'{FOLDER}/final-delivery/current-evidence.json'
REVIEW_STAGE = 'FAMILY-INDEPENDENT-REVIEW'


def keep_index(relative, value):
    """Create the exact granted leaf or verify its already durable bytes."""
    path = native.local_path(ROOT / relative)
    data = native.encoded(value)
    if not path.exists():
        return native.durable(path, data)
    current = native.ref(path)
    assert current['sha256'] == hashlib.sha256(data).hexdigest()
    return current


raw_binding, handoff_path, index_path = sys.argv[1:]
binding = json.loads(raw_binding)
ledger = review._Ledger(binding)
scope = ledger.stage(review.PROMOTE_STEPS)
assert ledger.actor['assignment_id'] == 'family-private-promoter'
assert all(path in ledger.actor['fit']['writes'] for path in (REVIEW_PATH, DELIVERY_PATH))
handoff_ref = review._ref(handoff_path, ledger.reads)
assert handoff_ref in ledger.actor['context']
pindex = review._ref(index_path, ledger.reads)
assert (ROOT/pindex['path']).parent == scope and Path(pindex['path']).name == 'promotion-index.json'
selected = ed._read_ref(handoff_ref, ledger.reads)
index = ed._read_ref(pindex, ledger.reads)
assert index['schema_version'] == 1 and index['kind'] == 'family_private_promotion_index'
assert index['selection'] == handoff_ref
assert tuple(row['work_id'] for row in index['rows']) == tuple(legacy.FAMILY_OUTPUTS)
acceptance = ledger.state('verified_current', REVIEW_STAGE, ledger.task, ROOT, ledger.folder)
assert acceptance['acceptance_id'] == selected['acceptance_id'] and selected['inspection'] in acceptance['inspection']
stage = ledger.o['subtasks'][REVIEW_STAGE]
firsts = ledger.state('candidate_set', REVIEW_STAGE, ledger.task, ROOT, ledger.folder)
matches = ledger.state('review_set', REVIEW_STAGE, firsts, ROOT, ledger.folder)
sets = []
for identifier in firsts + matches:
    record = ledger.o['candidates'].get(identifier) or ledger.o['reviews'][identifier]
    origin = ledger.o['assignments'][record['assignment_id']]
    artifact_id = record.get('artifact_id') or record['findings']
    source, _ = ledger.artifact_source(artifact_id, origin)
    roster = review._bound_family_roster(ledger, origin, stage)
    function = 'reconstruction' if identifier in firsts else 'fidelity'
    bound = {**binding, 'assignment':origin['assignment_id'], 'actor':origin['native_id']}
    members = review._read_family_index(ledger, source, roster, bound, function)
    assert [row['package'] for row in members] == [row['package'] for row in selected['rows']]
    sets.append({'id':identifier,'function':function,'ordered_set':source,'roster':roster})
assert len(sets) == 4
count = 0
for row, expected in zip(index['rows'], selected['rows'], strict=True):
    assert (row['position'],row['work_id']) == (expected['position'],expected['work_id'])
    record = ed.read_record(row['accepted'], 'accepted_edition', ledger.reads)
    response = ed._read_ref(row['observed'], ledger.reads)
    assert response['owner_result']['record'] == row['accepted']
    assert response['owner_result']['candidate'] == expected['candidate'] and response['exit'] == 0
    assert record['owner'] == binding and record['manifest'] == expected['manifest']
    assert record['internal_acceptance'] == expected['approval']
    count += ed._read_ref(record['part_results'], ledger.reads)['count']
assert count == 12
plan, = [item for item in ledger.actor['context'] if item['path'].endswith('1065D00E/plan.json')]
common = {'schema_version':1,'plan':plan,'task':ledger.task['task_id'],
          'execution':binding['execution'],'generation':binding['generation'],'selection':handoff_ref}
body = {**common,'kind':'family_current_review_evidence','acceptance_id':selected['acceptance_id'],
        'original_synthesis':selected['synthesis'],'manager_inspection':selected['inspection'],'sets':sets,
        'rows':[{key:row[key] for key in ('position','work_id','package','reconstruction','fidelity','layout','criteria')}
                for row in selected['rows']]}
with builds._lock(scope/'closeout-indexes'):
    ledger.unchanged()
    review_ref = keep_index(REVIEW_PATH, body)
    delivery_ref = keep_index(DELIVERY_PATH, {**common,'kind':'family_current_private_delivery_evidence',
        'work_reviews':review_ref,'promotion_index':pindex,'parts':count,'rows':index['rows']})
    observed = []
    for item in (review_ref, delivery_ref):
        file = ROOT/item['path']
        mode = S_IMODE(file.stat().st_mode)
        assert mode == 0o600 and file.stat().st_nlink == 1 and native.ref(file) == item
        observed.append({'ref':item,'bytes':file.stat().st_size,'mode':mode})
    evidence = builds._keep(scope/'closeout-indexes'/'receipt.json',{
        'binding':binding,'promotion_index':pindex,'selection':handoff_ref,'indexes':observed})
ledger.unchanged()
print(json.dumps({'indexes':observed,'receipt':evidence}),flush=True)
