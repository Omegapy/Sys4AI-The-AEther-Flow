from closeout_owner import *
C=json.loads((E/'final-coverage-closeout.json').read_text())
CH=json.loads((TARGET/'Verification/aether-initialization/qualification-manager/closeout/qualification-closeout-result.json').read_text())
OBS={x['criterion']:x['evidence'] for x in CH['criteria']}
OTHER={
'TASK-001':[
'Original SETUP archive and protected-file manifest record 178 originals, selected Git/source identities, exact scopes and source/PDF recovery. Current SETUP owner attestation preserves approved plan3 and the source TRD.',
'Actual parent and child manager reservation, launch, role-read and activation receipts identify sole writers and inherited settings; the selected factual registry entry is retained. Completed child309 and original-owner attestations preserve the real identities.',
'Initial availability observations were retained; exact writing bytes and missing runtime dependencies were supplied only under their later separate authorizations. No substitute source or unrequested suite was used.'
],
'TASK-002':[
'One actual prepare-existing operation project-setup-977d2abe235e4296bb1b65076714ce81 adopted the v14 starter and recorded preservation plus one sys4ai-the-aether-flow registry entry.',
'The actual setup result and current original-owner attestation retain built-in structure, identity and static-package assessments; optional/runtime states are separately reported by later owners.',
'Original setup/idempotence and same-request recovery contracts were inspected; no duplicate setup trial or injected interruption rehearsal was performed.'
],
'TASK-003':[
'Installed physics research/publication policies, mandatory SPECS reachability and five physics role bundles state the source/target distinction, research modes and supported outcome boundaries. Existing authority files and native ownership rules remain intact.',
'The exact 29979-byte specialization was installed unchanged with SHA256867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87; original scientific participants recorded complete parent/specialization reads.',
'Fresh filesystem catalog/pair checks covered the actual role additions and retained operational names. Current original governance owner revalidated its unchanged contribution; no dummy role cases were used.',
'The policy carries the approved essential-testing scope and all-page PDF review. It retains the distinct scientific and delivery evidence dimensions without importing Mathematics test campaigns.'
],
'TASK-004':[
'Thin source/problem/result/family records preserve both research modes, assumptions and independently reported evidence states. Actual current family validation passed for all nine delivered documents.',
'The selected validator retains current path/label/source digest, writer, admission and dependency checks. Its original worker revalidated the exact unchanged contribution and its 87-reference output closure.',
'The selected focused adapter check covers valid records, stale-source rejection and the concrete lifecycle-consistency repair. The same evidence was reused; no broad synthetic matrix was run.'
],
'TASK-005':[
'The family records all nine canonical source/output paths and shared dependencies. Read-only original PDF recovery copies match the baseline; current delivery refs resolve.',
'The restored references.bib is exactly the 16 comprehensive-source entries, 5028 bytes, SHA2567ec27f2077e97eb1cf2648e3714dbe459db956443debbf6c2ad98f027aeb8962. Original citation-key coverage was checked and reused by the build.',
'The comprehensive source remains self-contained and original scientific TeX bytes are unchanged; current bibliography-owner attestation confirms its precise restored-file boundary.'
],
'TASK-012':[
'Manager-reviewed preservation and current owner receipts retain the original-file comparison, exact source/PDF recovery, approved README/PDF/bibliography exceptions and later scoped app/provider preservation. Child309 completed with reconciled ordinary workers; session/service cleanup retains its explicit PDF-tab limit. The final plan inspection is appended separately after evidence.',
'The reviewed final coverage maps all55 requirements and12 tasks in both directions, retaining REQ014 not_required and REQ051 superseded. It binds the113-page corpus review, actual current owner evidence, browser and auxiliary-history limits, and excludes unrun campaigns.',
'The exact refreshed target RESULT.md and final-preservation.json state installed/configured/authorized/dependency/static/runtime evidence and current child completion separately. Named plan tracking is in_progress; final plan confirmation, parent Task and native goal completion remain outside this worker. No scientific proof, Git or external publication is claimed.'
]}
STEP={
'TASK-001':'Original setup baseline comparison and current SETUP attestation retain protected hashes/modes, exact writes and selected registration; no suite rerun.',
'TASK-002':'Original setup receipt and built-in static assessment were reused; current owner attests unchanged adopted/preserved package scope.',
'TASK-003':'Original governance diff, normal role-pair/binding checks and exact writing digest were retained and revalidated by the original owner.',
'TASK-004':'The selected original adapter checks and actual repaired nine-current-delivery family validation are retained; no repeat executed here.',
'TASK-005':'Exact authoritative bibliography/citation dependency inspection is retained and was used by the actual production batch.',
'TASK-006':'Original bounded denied-read/write/network and cancellation/limit observations, source/review assertions and targeted real-defect repairs remain attributed. Current child delivery attestation and freshness evidence pass.',
'TASK-007':'Original nine current PDFs have67 durable process receipts and113 exact page observations. One necessary recovery rerun followed actual lost aggregate telemetry; eligible unchanged image observations were reused. No source/layout edit or new render occurred in closeout.',
'TASK-008':'Actual normal ontology publication/compile, memory validation/session entry and integrated retrieval were reused. Final authorized operational memory publication/supersession has its own receipt.',
'TASK-009':'Current source-bound Home/guide and original static launcher checks were reviewed by their original owners. Runtime claims retain the original app-session provenance.',
'TASK-010':'Original real native input/candidate/mapped-review/senior/implementer chain, frozen retrieval, collaboration and three-page retained audit were directly accepted. Later same-artifact administrative attestations preserve all original scientific bytes and independence.',
'TASK-011':'Actual selected Home/Work/Knowledge/TeX/PDF link and session/service cleanup passed after a targeted mirror-path repair. Later completed309 isolated read passed under existing bounds; browser page-content and popup closure remain a separate disclosed limit.',
'TASK-012':'Existing final diff/hash and current scoped preservation/owner receipts are reused with the exact refreshed reports and full coverage. Named plan validation accompanies every mutation; the final protected-path observation is appended after current evidence, without another test suite.'
}
def payload(row):
 tid=row['task_id']; observations=OTHER.get(tid) or [OBS[x] for x in row['acceptance_criteria']]
 description='Acceptance criteria addressed:\n'+'\n'.join(f'{i+1}. {x}' for i,x in enumerate(row['acceptance_criteria']))+'\nPlanned verification step classified passed at its stated scope:\n'+'\n'.join(row['verification_steps'])
 observed='Existing original-owner evidence inspected for tracking; no checks rerun by this worker.\n'+'\n'.join(f'Criterion {i+1}: {x}' for i,x in enumerate(observations))+'\nVerification observation: '+STEP[tid]
 refs=[C['evidence'][k] for k in row['evidence_keys']]
 loc='; '.join(x['path']+' sha256:'+x['sha256'] for x in refs)
 level={'TASK-004':'targeted_tests_passed','TASK-006':'runtime_observed','TASK-007':'runtime_observed','TASK-008':'runtime_observed','TASK-010':'end_to_end_verified','TASK-011':'runtime_observed'}.get(tid,'static_checks_passed')
 return {'evidence_type':'inspection','result_status':'passed','description':description,'locator_or_command':loc,'observed_result':observed,'verification_level':level,'observation_source':'agent','summary':f'Record existing criterion-linked evidence for {tid}; retain original producer and scope.','authority_basis':AUTH}
if __name__=='__main__':
 for row in C['reverse']:
  tid=row['task_id']
  mutate(tid+'-start',['update-task',PLAN,tid],{'patch':{'status':'in_progress'},'summary':f'Record separately authorized completed implementation as started for {tid}.','authority_basis':AUTH})
  p=payload(row);dump(OUT/f'{tid}-evidence-payload.json',p)
  mutate(tid+'-evidence',['record-evidence',PLAN,tid],p)
  mutate(tid+'-complete',['update-task',PLAN,tid],{'patch':{'status':'completed'},'summary':f'Record actual scoped acceptance for {tid}; plan completion remains reserved.','authority_basis':AUTH})
