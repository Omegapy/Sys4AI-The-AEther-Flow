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

inspection_ref = ref(BASE / 'corpus-manager-SEN-reader-round5-inspection.json')
assert inspection_ref['sha256'] == args.inspection_sha256
inspection = json.loads((ROOT / inspection_ref['path']).read_bytes())
assert inspection['status'] == 'passed_for_current_proposal_acceptance_only'
s = state(); o = s['orchestration']
assert s['revision'] == expected_revision == inspection['task_revision'] + 3 and s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
assert o['assignments']['G5-CORPUS-SEN']['state'] == 'completed'
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
syn = owner.synthesis_current(o, 'G5-SYNTHESIS-CORPUS-R5', s, ROOT, TASKDIR)
assert syn['dispositions'] == inspection['canonical_dispositions']
canonical = TASKDIR / 'artifacts/orchestration/G5-CORPUS-SEN-R5-SYNTHESIS.json'
assert ref(canonical)['sha256'] == inspection['handoff']['sha256']
assert canonical.read_bytes() == (ROOT / inspection['handoff']['path']).read_bytes()
final = json.loads(canonical.read_bytes())
policy = TASKDIR / 'artifacts/orchestration/G5-POLICY-CORPUS-INVENTORY.json'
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
    process, value = board('corpus-SEN-reader-round5-final-manager-digest-page-'+str(offset)+'.json', ['digest','--subtask','CORPUS-INVENTORY','--items','20','--offset',str(offset)])
    pages.append({'process':process,'returned':value['returned'],'remaining':value['remaining'],'total':value['total']})
    items.extend(value['items'])
    if not value['remaining']:break
    assert value['returned']>0
    offset+=value['returned']
digest_ref=keep('corpus-SEN-reader-round5-final-manager-digest.json',{'pages':pages,'items':items,'remaining':0,'total':len(items)})
assert items == [], 'Actual nonempty current board needs its exact material disposition before acceptance; preserve returned pages and reconcile only this tail.' 
payload = keep('corpus-SEN-reader-round5-final-snapshot-payload.json', {'operation_id':'corpus-senior-reader-r5-acceptance','selected_ids':[]})
snapshot_ref, snapshot = board('corpus-SEN-reader-round5-final-snapshot-receipt.json', ['snapshot','--payload-file',payload['path']])
assert set(snapshot)=={'path','sha256'} and ref(snapshot['path'])==snapshot
assert snapshot['path'].endswith('/snapshots/corpus-senior-reader-r5-acceptance.json')
board_ref = keep('corpus-manager-SEN-reader-round5-board-disposition.json', {
    'task_revision':expected_revision, 'synthesis':ref(canonical), 'inspection':inspection_ref,
    'digest':digest_ref, 'snapshot_receipt':snapshot_ref, 'snapshot':snapshot,
    'material_dispositions':final['material_dispositions'],
    'current_disposition':'The complete selected current digest contains no eligible message or outstanding current material thread. The three distinct incidents and unknowns, current first/final assessments, original and current audit/wrapper failures and corrections, original G04M/G05T/D02 repairs and all16 typed consumer duties remain explicitly retained and assessed in the exact senior material dispositions and manager inspection.',
    'limits':'Empty board coverage does not erase historical context, certify pristine independence, discharge mathematics or grant new proof credit.'})
assert state()['revision'] == expected_revision
inspection_refs = [inspection_ref, inspection['terminal_observation'], board_ref,
                   *inspection['prior_substantive_inspections'], final['material_dispositions'], final['implementation_contract']]
inspection_refs=[{k:r[k] for k in ('path','sha256')} for r in inspection_refs]
for r in inspection_refs:assert ref(r['path'])==r
spec = {'label':'acceptance-SEN-reader-r5','kind':'acceptance.record',
        'data':{'acceptance_id':'G5-ACCEPTANCE-CORPUS-R5','synthesis_id':'G5-SYNTHESIS-CORPUS-R5','inspection':inspection_refs},
        'summary':'Accept the exact current coherent corpus round5 senior proposal after registered current mapped passes, material inspection and actual stopped owner.',
        'evidence':['Manager inspection '+inspection_ref['path']+' SHA256 '+inspection_ref['sha256'],
                    'All three original criteria, exact selected inventory/finite integration contract, all actual selected native pages and genuine promotion/freshness inspected. Exact current references and the attributed G5 common observation were checked within actual coverage; unchanged successful long public validation was not replayed solely for ownership transfer.',
                    'All three distinct exposure limitations, preserved failures/corrections and all remaining scientific/specification duties remain attributable.'],
        'current_summary':'Original014 current corpus renewal under sole MANAGER-G5; completed012/013/014 history and sole active015 remain, with all33 requirements,34units and nine papers retained.',
        'next_step':'After actual acceptance terminal, prepare and materially rebind the same separate implementer, require current reads/checkpoints and a NEW substantive release for finite map integration; original014 verification and full later scope remain.'}
request = keep('corpus-acceptance-SEN-reader-r5-request.json', spec)
run = subprocess.run([PYTHON,'-B','-u',str(BASE/'corpus_event.py'),request['path']],capture_output=True,text=True)
rr = keep('corpus-acceptance-SEN-reader-r5-wrapper-return.json', {'argv':run.args,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr})
print(run.stdout, run.stderr, flush=True)
assert run.returncode == 0, rr
assert state()['revision'] == expected_revision + 1
print(json.dumps({'revision':state()['revision'],'acceptance':'G5-ACCEPTANCE-CORPUS-R5','scope':'Proposal accepted only; no map write or original014 verification.'}),flush=True)
