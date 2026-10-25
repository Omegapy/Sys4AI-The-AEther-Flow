"""Prepare same-native mapped review inputs after the complete current candidate set."""
from team import *
s=state();o=s['orchestration'];st=o['subtasks']['PROJECTOR'];assert st['round']==6
terminal_path=BASE/'projector-r6-actual-terminal-roster.json'
terminal=json.loads(terminal_path.read_bytes())
assert terminal['tool']=='collaboration.list_agents'
observed=terminal['result']['agents']
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
assert set(owner.candidate_set(o,'PROJECTOR',s,ROOT,TASKDIR))=={'G5-CANDIDATE-PROJECTOR-A-R6','G5-CANDIDATE-PROJECTOR-B-R6'}
for letter in ['A','B']:
 assert o['assignments']['G5-PROJECTOR-'+letter]['state']=='completed'
 native=o['assignments']['G5-PROJECTOR-'+letter]['native_id']
 assert any(r['agent_name']==native and (r['agent_status']=='completed' or isinstance(r['agent_status'],dict) and 'completed' in r['agent_status']) for r in observed)
 c=o['candidates']['G5-CANDIDATE-PROJECTOR-'+letter+'-R6'];assert c['baseline']==st['digest'] and c['round']==6
cat=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True))
cr=ref(save('catalog-projector-reviewers-round6.json',cat))
policy=json.loads((ROOT/artifact_ref('G5-POLICY-PROJECTOR')['path']).read_bytes())
instructions=(BASE/'projector-reviewer-instructions-round6.md').read_text();ir=ref(str((BASE/'projector-reviewer-instructions-round6.md').relative_to(ROOT)))
for letter,available in [('A',2),('B',1)]:
 aid='G5-PROJECTOR-R'+letter;a=o['assignments'][aid];assert a['state']=='completed' and a['observations'] and a['slot']=='REVIEWER-'+letter
 assert aid in policy['participants'] and policy['participants'][aid]['namespace']==str((TASKDIR/'artifacts/orchestration/work'/aid/'collaboration').relative_to(ROOT))
 role=copy.deepcopy(a['role']);role['catalog']=cr;r=next(x for x in cat['valid_roles'] if x['name']==role['name'])
 for key in ['agents_sha256','role_sha256']:assert r[key]==role[key]
 assert ref(role['agents_path'])['sha256']==role['agents_sha256'] and ref(role['role_path'])['sha256']==role['role_sha256']
 candidate=artifact_ref('G5-PROJECTOR-'+letter+'-R6-CANDIDATE');assert ref(candidate['path'])==candidate
 cp=json.loads((BASE/('contract-'+aid+'.json')).read_bytes())
 cp.update(role=role,baseline=baseline_ref('PROJECTOR'),inputs=st['baseline']['inputs'],additional_context=[candidate,ir],deliverable='Immutable review-round6.json covering the exact assigned current full proposal, all original criteria, actual current first assessment, current evidence audit and own reviewed native research_draft PDF; later current senior/implementation applicability of the retained positive/negative/calibration campaign explicit.',instructions=instructions+'\nExact current mapping: G5-CANDIDATE-PROJECTOR-'+letter+'-R6 from G5-PROJECTOR-'+letter+'. Canonical candidate '+json.dumps(candidate)+'. Same original native reviewer and inherited settings. Preserve prior review history; no automatic current pass. Current other-candidate/verdict/senior contents remain excluded until your own current first assessment is preserved and the manager releases the proper exchange. Read every direct context and selected current input; send accurate role/input acknowledgement and remain live for committed reads, admitted checkpoint and explicit substantive release. No pre-release writes, native calls or nested agents.\n')
 cpath=save('contract-'+aid+'-round6.json',cp)
 fit=copy.deepcopy(a['fit']);fit['deliverable']=cp['deliverable'];fit['stop']='Exact assigned current proposal review and native draft handoff complete or a concrete preserved defect; stop writes and all owned processes.'
 runtime=copy.deepcopy(a['runtime']);runtime['available_slots']=available
 runtime['evidence']=[ref(save('native-'+aid+'-round6.json',{'actual_roster':ref(str((BASE/'projector-r6-actual-terminal-roster.json').relative_to(ROOT))),'observation':'The bound actual terminal receipt observes both solvers completed. A fresh capacity/settings/role observation is still required at each later material input commit; this preparation does not claim a live roster or grant. Prior exact mapped reviewer completion is retained canonically; no new stopped status is inferred from current roster omission. Same native reviewer will restore via supported material-input followup, not a replacement.','inheritance':'Same actual original native identity and exact inherited model/effort with no overrides.','context':'Same-originator current-version mapped review. Only own assigned current candidate, common frozen inputs and review instructions are supplied; no root comparative/scientific finding or other current verdict is transmitted. Preserve own current first assessment before peer current findings.'}))]
 payload={'assignment_id':aid,'role':role,'fit':fit,'runtime':runtime,'context':[baseline_ref('PROJECTOR'),*st['baseline']['inputs'],candidate,ir,ref(cpath)],'reason':'Same mapped reviewer for current round6 originating candidate after genuine whole-adapter Native R9 and Target R8 typed-binding refresh with current delivery applicability, unchanged science and retained R8 native evidence and no new scientific initial pass; exact original three criteria and complete six-role team retained.'}
 save('inputs-handoff-'+aid+'-round6-pending.json',payload)
 print(json.dumps({'assignment':aid,'contract':ref(cpath),'context':payload['context']}),flush=True)
