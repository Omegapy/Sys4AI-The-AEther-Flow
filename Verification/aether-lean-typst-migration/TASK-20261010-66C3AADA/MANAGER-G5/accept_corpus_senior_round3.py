"""Current board disposition and one acceptance event after actual registration."""
from operate import *

def keep(name, value):
    path = BASE / name
    with path.open('x') as f:
        json.dump(value, f, indent=2); f.write('\n')
    return ref(path)

inspection_ref = ref(BASE / 'corpus-manager-SEN-round3-inspection.json')
assert inspection_ref['sha256'] == 'b92a59cfd2cd98134c368e57216032e9bcaff7a1099138a97c6fd34f19bb7301'
inspection = json.loads((ROOT / inspection_ref['path']).read_bytes())
assert inspection['status'] == 'passed_for_current_proposal_acceptance_only'
s = state(); o = s['orchestration']
assert s['revision'] == 1193 and s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
assert o['assignments']['G5-CORPUS-SEN']['state'] == 'completed'
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
syn = owner.synthesis_current(o, 'G5-SYNTHESIS-CORPUS-R3', s, ROOT, TASKDIR)
assert syn['dispositions'] == inspection['canonical_dispositions']
canonical = TASKDIR / 'artifacts/orchestration/G5-CORPUS-SEN-R3-SYNTHESIS.json'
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

digest_ref, digest = board('corpus-SEN-round3-final-manager-digest.json', ['digest','--subtask','CORPUS-INVENTORY','--items','20'])
assert digest['remaining'] == 0 and digest['items'] == [], 'Current nonempty board must receive exact material disposition before acceptance.'
payload = keep('corpus-SEN-round3-final-snapshot-payload.json', {'operation_id':'corpus-senior-r3-acceptance','selected_ids':[]})
snapshot_ref, snapshot = board('corpus-SEN-round3-final-snapshot-receipt.json', ['snapshot','--payload-file',payload['path']])
board_ref = keep('corpus-manager-SEN-round3-board-disposition.json', {
    'task_revision':1193, 'synthesis':ref(canonical), 'inspection':inspection_ref,
    'digest':digest_ref, 'snapshot_receipt':snapshot_ref, 'snapshot':snapshot,
    'material_dispositions':final['material_dispositions'],
    'current_disposition':'The complete selected current digest contains no eligible message or outstanding current material thread. The three distinct incidents and unknowns, current first/final assessments, original and current audit/wrapper failures and corrections, original G04M/G05T/D02 repairs and all16 typed consumer duties remain explicitly retained and assessed in the exact senior material dispositions and manager inspection.',
    'limits':'Empty board coverage does not erase historical context, certify pristine independence, discharge mathematics or grant new proof credit.'})
assert state()['revision'] == 1193
inspection_refs = [inspection_ref, inspection['terminal_observation'], board_ref,
                   *inspection['prior_substantive_inspections'], final['material_dispositions'], final['implementation_contract']]
spec = {'label':'acceptance-SEN-r3','kind':'acceptance.record',
        'data':{'acceptance_id':'G5-ACCEPTANCE-CORPUS-R3','synthesis_id':'G5-SYNTHESIS-CORPUS-R3','inspection':inspection_refs},
        'summary':'Accept the exact current coherent corpus round3 senior proposal after registered current mapped passes, material inspection and actual stopped owner.',
        'evidence':['Manager inspection '+inspection_ref['path']+' SHA256 '+inspection_ref['sha256'],
                    'All three original criteria, exact selected inventory/finite integration contract, all eleven native pages and genuine promotion/freshness inspected. 572 exact refs matched; retained successful Research readers were not replayed.',
                    'All three distinct exposure limitations, preserved failures/corrections and all remaining scientific/specification duties remain attributable.'],
        'current_summary':'Original014 remains active under sole MANAGER-G5; all33 requirements,34units and nine papers retained.',
        'next_step':'After actual acceptance terminal, prepare and materially rebind the same separate implementer, require current reads/checkpoints and a NEW substantive release for finite map integration; original014 verification and full later scope remain.'}
request = keep('corpus-acceptance-SEN-r3-request.json', spec)
run = subprocess.run([PYTHON,'-B','-u',str(BASE/'corpus_event.py'),request['path']],capture_output=True,text=True)
rr = keep('corpus-acceptance-SEN-r3-wrapper-return.json', {'argv':run.args,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr})
print(run.stdout, run.stderr, flush=True)
assert run.returncode == 0, rr
assert state()['revision'] == 1194
print(json.dumps({'revision':1194,'acceptance':'G5-ACCEPTANCE-CORPUS-R3','scope':'Proposal accepted only; no map write or original014 verification.'}),flush=True)
