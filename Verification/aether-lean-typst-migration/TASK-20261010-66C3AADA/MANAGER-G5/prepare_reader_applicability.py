"""Prepare a genuine originating owner's applicability refresh after maintenance."""
from team import *

sid, aid, maintenance_result = sys.argv[1:]
assert (sid,aid) in [('FORMAT-POLICY','G5-FORMAT'),('RUNTIME','G5-RUNTIME'),('ROLE-CUTOVER-PREP','G5-ROLE')]
s=state();a=s['orchestration']['assignments'][aid];st=s['orchestration']['subtasks'][sid]
assert a['state']=='completed'
result=s['orchestration']['results'][st['verified'][-1]['result_id']]
round_number=st['round']+1
tag=aid+'-reader-r'+str(round_number)
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
upstream=[]
for dependency in st['baseline']['dependencies']:
 verification=owner.verified_current(s['orchestration'],dependency,s,ROOT,TASKDIR)
 if verification['result_id']:
  delivered=s['orchestration']['results'][verification['result_id']]
  upstream.extend(artifact_ref(identity) for identity in delivered['artifact_ids'])
 upstream.extend(verification['inspection'])
catalog=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True))
cr=ref(save('catalog-'+tag+'.json',catalog));chosen=next(x for x in catalog['valid_roles'] if x['name']=='project-sub-agent')
role=dict(name=chosen['name'],agents_path=chosen['agents_file'],role_path=chosen['role_file'],agents_sha256=chosen['agents_sha256'],role_sha256=chosen['role_sha256'],catalog=cr)
assert all(role[k]==a['role'][k] for k in ('name','agents_path','role_path','agents_sha256','role_sha256'))
for item in result['changes']: assert ref(item['path'])==item,item['path']
sources=[artifact_ref(result['artifact_ids'][0]),ref(maintenance_result),ref(str((BASE/'records-capacity-inspection.json').relative_to(ROOT))),*upstream,*result['changes']]
sources += [ref(p) for p in ['tools/physics/source_records.py','.agents/skills/communication/SKILL.md','.agents/skills/communication-physics-writing/SKILL.md','.agents/skills/communication-physics-writing/references/lean-typst-publication.md']]
b=copy.deepcopy(st['baseline']);b.update(objective='Revalidate unchanged '+sid+' against current exact reader/dependency context.',deliverable='Immutable current applicability result for every original criterion; no product mutation.',authority='Existing full-plan continuation; scoped originating-owner applicability refresh only.',rationale='Original worker validates unchanged evidence against current upstream context without repeating unaffected execution.',stop='Original criteria current with exact provenance or concrete gate; no unrelated reruns.')
b['writes']=[a['fit']['writes'][0]]
special={
 'FORMAT-POLICY':'Read complete communication parent then unchanged pinned physics-writing specialization then migration adapter then exact current assignment/evidence, in that order. Verify original five delivered format files and protected root/writing bytes; retain exact original package/adoption/ownership-map provenance. Current captured Task admission and pure map/current-collaboration checks suffice for changed reader context. Do not rehash superseded maintenance live paths as if they remained original pins: those observations are history and current repair receipts supply their explicit successor. No scientific authoring or package/role/policy adoption.',
 'RUNTIME':'Pinned toolchain/runtime selection/provisioning and Python environment remain unchanged. Recheck current exact delivered source/selection/provenance references and actual provider admission. Reuse complete prior toolchain inventory, version, package, ignore and Python-preservation observations with explicit unchanged applicability; do not fetch, reprovision, call pip/lake update or repeat executable version/compatibility probes. No Lean/Lake/Typst/Node/PDF runtime invocation is authorized. Current boundary qualification is the later NATIVE owner duty. Report an actual changed runtime pin rather than treating unchanged framework edits as altered binaries.',
 'ROLE-CUTOVER-PREP':'Current exact role pairs and their prior accepted/adopted catalog are unchanged. Validate the live catalog with the installed read-only helper; independently assess the original seven-pair criteria and protected scientific/authority sections against retained exact adoption evidence. No role/index writes, new staging changes or package publication. The baseline criterion mentioning staged catalog is already performed history; establish current applicability without pretending to perform a new role adoption.'
 }[sid]
contract=dict(task_id=TASK,execution_id='EXEC-LEAN-TYPST-20261010',generation=5,assignment_id=aid,subtask=sid,round=round_number,native_id=a['native_id'],role=role,criteria=b['criteria'],reads=b['reads'],writes=b['writes'],protected=b['protected'],sources=sources,
 instructions=['Read SOUL, exact current pair, all three direct contexts and this complete contract; acknowledge actual digests with send_message then remain live in wait_agent for committed assignment.reads and collaboration/work release. No evidence writes before release.',
 'Same original generic owner and inherited exact model/effort. No nested agents, Task/plan/role/index/knowledge/Git/external writes. New own evidence only in round'+str(round_number)+'; preserve every old result and failure.',
 special,
 'Every original dependency and criterion remains unchanged. Distinguish previous owner execution from your new current source/admission inspection. Historical admission never supplies a current lease. Do not claim native/formal/scientific/PDF qualification; those exact changed contexts remain held for their proper owners.',
 'Use four current collaboration checkpoints and a concise affected-context notice only if material. Return full immutable result with all original criterion dispositions, unchanged delivered files, exact source/check/admission refs, actual limitations, stopped writes and terminal shell state. A thin reference leaf is useful but no deletion or evidence pruning is authorized. Report precise changed-input defects rather than broad exploratory work.'],
 required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'.agents/skills/collaborate/SKILL.md','.agents/skills/communication/SKILL.md'],scope='Pure original-owner applicability against current prerequisite verification; no product changes.')
cp=ref(save('contract-'+tag+'.json',contract));b['inputs']=[artifact_ref('G5-POLICY-'+sid),cp]
fit=copy.deepcopy(a['fit']);fit.update(reads=b['reads'],writes=b['writes'],deliverable=b['deliverable'],stop=b['stop'],rationale=b['rationale'])
prepared=dict(baseline=b,role=role,fit=fit,contract=cp,tag=tag,prior_result=result['result_id'],scope_assessment='Same narrow prescriptive revalidation function: no domain design or scientific authorship; project-sub-agent remains suitable.',native_id=a['native_id'])
save('prepared-'+tag+'.json',prepared)
print(json.dumps({'prepared':ref(str((BASE/('prepared-'+tag+'.json')).relative_to(ROOT))),'contract':cp,'native_id':a['native_id'],'round':round_number}))
