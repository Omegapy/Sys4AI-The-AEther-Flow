"""Current board disposition and one acceptance event after actual registration."""
from operate import *
import argparse
parser=argparse.ArgumentParser()
parser.add_argument("--inspection-sha256",required=True)
parser.add_argument("--expected-revision",type=int,required=True)
args=parser.parse_args()
expected_revision=args.expected_revision

def keep(name, value):
    path = BASE / name
    with path.open('x') as f:
        json.dump(value, f, indent=2); f.write('\n')
    return ref(path)

inspection_ref = ref(BASE / 'foundations-manager-SEN-round3-inspection-v2.json')
assert inspection_ref['sha256'] == args.inspection_sha256
inspection = json.loads((ROOT / inspection_ref['path']).read_bytes())
assert inspection['status'] == 'passed_for_current_proposal_acceptance_only'
s = state(); o = s['orchestration']
assert s['revision'] == expected_revision == inspection['task_revision'] + 3 and s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
assert o['assignments']['G5-FOUNDATIONS-SEN']['state'] == 'completed'
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
syn = owner.synthesis_current(o, 'G5-SYNTHESIS-FOUNDATIONS-R3', s, ROOT, TASKDIR)
assert syn['dispositions'] == inspection['canonical_dispositions']
canonical = TASKDIR / 'artifacts/orchestration/G5-FOUNDATIONS-SEN-R3-SYNTHESIS.json'
assert ref(canonical)['sha256'] == inspection['handoff']['sha256']
assert canonical.read_bytes() == (ROOT / inspection['handoff']['path']).read_bytes()
final = json.loads(canonical.read_bytes())
policy = TASKDIR / 'artifacts/orchestration/G5-POLICY-FOUNDATIONS.json'
prefix = [PYTHON, '-B', '-u', '.agents/skills/collaborate/scripts/collaborate.py',
          '--project-root', str(ROOT), '--task-path', str((TASKDIR / 'task.json').relative_to(ROOT)),
          '--assignment', 'MANAGER-G5', '--actor', '/root/migration_manager_g5',
          '--execution', 'EXEC-LEAN-TYPST-20261010', '--generation', '5',
          '--policy-path', str(policy.relative_to(ROOT)), '--policy-sha256', ref(policy)['sha256']]

def board(name, suffix):
    run = subprocess.run(prefix + suffix, capture_output=True, text=True)
    rr = keep(name, {'argv':run.args,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr})
    assert run.returncode == 0 and run.stderr == '', rr
    return rr, json.loads(run.stdout)

pages=[];items=[];offset=0
while True:
    process, value = board('foundations-SEN-round3-final-manager-digest-page-'+str(offset)+'.json', ['digest','--subtask','FOUNDATIONS','--items','20','--offset',str(offset)])
    pages.append({'process':process,'returned':value['returned'],'remaining':value['remaining'],'total':value['total']})
    items.extend(value['items'])
    if not value['remaining']:break
    assert value['returned']>0
    offset+=value['returned']
digest_ref=keep('foundations-SEN-round3-final-manager-digest.json',{'pages':pages,'items':items,'remaining':0,'total':len(items)})
assert items == [], 'Actual nonempty current board needs its exact material disposition before acceptance; preserve returned pages and reconcile only this tail.' 
payload = keep('foundations-SEN-round3-final-snapshot-payload.json', {'operation_id':'foundations-senior-r3-acceptance','selected_ids':[]})
snapshot_ref, snapshot = board('foundations-SEN-round3-final-snapshot-receipt.json', ['snapshot','--payload-file',payload['path']])
assert set(snapshot)=={'path','sha256'} and ref(snapshot['path'])==snapshot
assert snapshot['path'].endswith('/snapshots/foundations-senior-r3-acceptance.json')
board_ref = keep('foundations-manager-SEN-round3-board-disposition.json', {
    'task_revision':expected_revision, 'synthesis':ref(canonical), 'inspection':inspection_ref,
    'digest':digest_ref, 'snapshot_receipt':snapshot_ref, 'snapshot':snapshot,
    'material_dispositions':final['material_dispositions'],
    'current_disposition':'The complete selected current digest contains no eligible message or outstanding current material thread. Exact historical manager exposure, any current disclosures and unknowns, both immutable first/final assessments, actual compile/export/replay outcomes and all retained individual mathematical and source-specification duties remain explicitly assessed in the exact senior material dispositions and manager inspection.',
    'limits':'Empty board coverage does not erase historical context, certify pristine independence, discharge mathematics or grant new proof credit.'})
assert state()['revision'] == expected_revision
inspection_refs = [inspection_ref, inspection['terminal_observation'], board_ref,
                   *inspection['prior_substantive_inspections'], final['material_dispositions'], final['selected_implementer_contract'], final['target_premise_addendum']]
inspection_refs=[{k:r[k] for k in ('path','sha256')} for r in inspection_refs]
for r in inspection_refs:assert ref(r['path'])==r
spec = {'label':'foundations-round3-acceptance-SEN-r3','kind':'acceptance.record',
        'data':{'acceptance_id':'G5-ACCEPTANCE-FOUNDATIONS-R3','synthesis_id':'G5-SYNTHESIS-FOUNDATIONS-R3','inspection':inspection_refs},
        'summary':'Accept the exact current coherent foundations round3 senior proposal after registered current mapped passes, material inspection and actual stopped owner.',
        'evidence':['Manager inspection '+inspection_ref['path']+' SHA256 '+inspection_ref['sha256'],
                    'All three original criteria, complete selected source/proof/obligation crosswalk and finite distinct-implementer contract, all actual selected native pages and genuine promotion/freshness inspected. Exact current references and the attributed G5 common observation were checked within actual coverage; unchanged successful long public validation was not replayed solely for ownership transfer.',
                    'All actual exposure limitations, preserved failures/corrections and the complete63selected/41home-owner/21open-owner scope remain attributable. A complete candidate export is not final integrated theorem acceptance; the exact2b output ceiling and other protections remain.'],
        'current_summary':'Original015 remains active under sole MANAGER-G5; all33 requirements,34units and nine papers retained.',
        'next_step':'After actual acceptance terminal, prepare the distinct separate implementer only against the exact accepted finite contract, with genuine independent target/operative trust preparation where required and current reads/checkpoints/NEW release before any integrated writes; original015 verification and full later scope remain.'}
request = keep('foundations-acceptance-SEN-r3-request.json', spec)
run = subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),request['path']],capture_output=True,text=True)
rr = keep('foundations-acceptance-SEN-r3-wrapper-return.json', {'argv':run.args,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr})
print(run.stdout, run.stderr, flush=True)
assert run.returncode == 0, rr
assert state()['revision'] == expected_revision + 1
print(json.dumps({'revision':state()['revision'],'acceptance':'G5-ACCEPTANCE-FOUNDATIONS-R3','scope':'Proposal accepted only; no independent target approval, integrated source write, scientific/formal acceptance or original015 verification.'}),flush=True)
