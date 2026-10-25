"""Conditional exact final-RB handoff preparation after real IMPL stop."""
from team import *
s=state();o=s['orchestration'];assert s['revision']==970
st=o['subtasks']['PROJECTOR'];assert st['round']==6 and o['assignments']['G5-PROJECTOR-IMPL']['state']=='completed'
import importlib.util
sp=importlib.util.spec_from_file_location('current_orch_final_rb',ROOT/'.agents/skills/agent-task/scripts/orchestration_state.py');ow=importlib.util.module_from_spec(sp);sys.modules[sp.name]=ow;sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));sp.loader.exec_module(ow)
ac=o['acceptances']['G5-ACCEPTANCE-PROJECTOR-R6'];ow.synthesis_current(o,ac['synthesis_id'],s,ROOT,TASKDIR)
terminal_ref=artifact_ref('G5-PROJECTOR-IMPL-R6-POSITIVE');assert terminal_ref['sha256']=='13dee243090af6af5836bf45a2c1266d0bad66f28a5922d0eaf2876ebc45ef24'
t=json.loads((ROOT/terminal_ref['path']).read_bytes());positive=t['positive_handoff'];d=json.loads((ROOT/positive['path']).read_bytes());assert d['acceptance']=='G5-ACCEPTANCE-PROJECTOR-R6' and d['current_owner']['baseline']==st['digest']
assert t['all_owned_work_shells_terminal'] and not t['remaining_owned_shell_sessions'] and not t['asynchronous_writes_pending']
aid='G5-PROJECTOR-RB';a=o['assignments'][aid];assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/projector_rb'
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
cat=json.loads(subprocess.check_output([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True));cr=keep('catalog-projector-final-rb-round6.json',cat);role=copy.deepcopy(a['role']);role['catalog']=cr
row=next(x for x in cat['valid_roles'] if x['name']==role['name'])
for k in ['agents_sha256','role_sha256']:assert row[k]==role[k]
for k,h in [('agents_path','agents_sha256'),('role_path','role_sha256')]:assert ref(role[k])['sha256']==role[h]
prep=BASE/'projector-final-rb-round6-preparation.md';paragraphs=prep.read_text().split('\n\n');assert paragraphs[1].startswith('This is conditional preparation only.')
paragraphs[1]='The distinct same implementer is actually stopped and canonically reconciled at969; exact terminal handoff '+terminal_ref['sha256']+' is registered at970. Its full positive handoff '+positive['sha256']+' binds two genuinely current integrated declaration exports '+d['exports'][0]['sha256']+' and '+d['exports'][1]['sha256']+'. G5-ACCEPTANCE-PROJECTOR-R6 remains current. This exact contract supplies actual evidence, not planned paths. Fresh material input commitment, required read acknowledgement, admitted checkpoints and explicit new release still precede work.'
instructions='\n\n'.join(paragraphs)
p=BASE/'projector-final-rb-instructions-round6.md'
with p.open('x') as f:f.write(instructions)
ir=ref(p)
extra=[artifact_ref('G5-PROJECTOR-B-R6-CANDIDATE'),terminal_ref,positive,artifact_ref('G5-PROJECTOR-SEN-R6-SYNTHESIS'),artifact_ref('G5-PROJECTOR-RB-R6-REVIEW'),artifact_ref('G5-PROJECTOR-RB-R4-INTEGRATED-REVIEW'),*d['exports'],d['typed_successors'],ref(BASE/'projector-positive-manager-inspection-round6.json'),ref(BASE/'projector-impl-positive-round6-terminal-roster.json'),ir,ref(prep)]
for r in st['baseline']['inputs']+extra:assert ref(r['path'])==r,r
cp=json.loads((BASE/'contract-G5-PROJECTOR-RB-round6.json').read_bytes());cp.update(role=role,baseline=baseline_ref('PROJECTOR'),inputs=st['baseline']['inputs'],additional_context=extra,instructions=instructions,criteria=st['baseline']['criteria'],deliverable='Immutable genuine final integrated-source scientific/nonvacuity leaves, full attributable review and current native research_draft handoff. Preserve mapped proposal pass and original three criteria; later sameIMPL current positive/causal-negative acceptance remains pending.',stop='Complete the exact integrated positive review/current draft or report a concrete mandatory defect; every owned process terminal and writes stopped for sameIMPL final handoff.')
cpr=keep('contract-G5-PROJECTOR-RB-integrated-round6.json',cp)
fit=copy.deepcopy(a['fit']);fit['deliverable']=cp['deliverable'];fit['stop']=cp['stop'];fit['rationale']='Same distinct designated reviewer must issue genuine current integrated-source reviews for necessary new export/target identities. This final review preserves original mapped proposal pass and earlier first assessments; no manager/implementer impersonation.'
obs=keep('native-G5-PROJECTOR-RB-integrated-round6-preparation.json',{'actual_implementer_terminal':ref(BASE/'projector-impl-positive-round6-terminal-roster.json'),'limits':'Preparation only. Fresh actual native roster/capacity/settings and retained exact sameRB terminal evidence still required before material input event. No current omitted-native completion inferred.','same_identity':a['native_id'],'role':role})
runtime=copy.deepcopy(a['runtime']);runtime['available_slots']=2;runtime['evidence']=[obs]
payload={'assignment_id':aid,'role':role,'fit':fit,'runtime':runtime,'context':[baseline_ref('PROJECTOR'),*st['baseline']['inputs'],*extra,cpr],'reason':'Genuine current accepted synthesis and actual stopped positive typed handoff require the same finalRB scientific/nonvacuity reviews for new exact integrated exports. Preserve old reviews, current candidate pass and every original final acceptance gate.'}
pr=keep('inputs-handoff-G5-PROJECTOR-RB-integrated-round6-pending.json',payload)
print(json.dumps({'contract':cpr,'instructions':ir,'pending':pr,'context_count':len(payload['context']),'writes':fit['writes']}),flush=True)
