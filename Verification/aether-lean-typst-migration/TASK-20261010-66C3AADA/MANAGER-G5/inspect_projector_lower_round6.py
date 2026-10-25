"""Independent exact immutable lower-leaf inspection; no native launch or Task writes."""
from operate import *
from unittest.mock import patch
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as fc;import run_confined as rc;import records_v2 as rec
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-TARGETS'
assembly=json.loads((w/'manager-assembly-round6.json').read_text());t=assembly['target_payload_pending_trust_policy']
assert assembly['owner_decisions_written']==[] and t['trust_policy'] is None and assembly['axiom_policy_payload_pending_review']['review'] is None
assert ref(t['declarations'][0]['target_specification_source']['path'])['sha256']=='1e0724eea692ab69265fb7da08c7c06be62fd490d1baf5c2d4d3c14f0020f08a'
assert ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean')['sha256']=='16e34c22234a67d023db015ff20b271036876e60e681a24226672a366a8c28f5'
assert ref('aether-flow-ontology/lean/AEtherFlow.lean')['sha256']=='41a2f8b1cdbb1d04288e7356beebeef29cfdcfbeba141970cc23fc560922fd89'
observations=[]
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('Native execution forbidden in manager immutable evidence inspection')), patch.object(rc,'_supervise_native',side_effect=AssertionError('Native supervisor forbidden in manager inspection')):
 env,compiled,serializer=fc._environment(assembly['environment'])
 assert rc.native_profile(env['profile'])['purpose']=='initial_qualification'
 for key in ['shared_compile','shared_export','template_compile','trusted_template_export']:
  ex,row,_=fc._execution(assembly[key]);assert ex['owner']['binding']['assignment']=='G5-PROJECTOR-TARGETS'
  assert ex['profile']==env['profile'] and ex['qualification']==env['qualification'] and ex['qualification'] is not None
  assert row['status']=='passed' and row['terminal_reaped'] and row['descendants_terminal']
  observations.append({'applicability':('retained_R5_compilation_currently_accepted' if key.endswith('compile') else 'fresh_R6_qualified_export'),'execution':assembly[key],'phase':ex['phase'],'status':row['status'],'terminal_reaped':row['terminal_reaped'],'descendants_terminal':row['descendants_terminal']})
 _,sh,shared=fc._raw_export(assembly['shared_export'])
 run,header,rows=fc._raw_export(assembly['trusted_template_export'])
 assert len(rows)==6089 and (ROOT/run['output']['path']).stat().st_size==222336422
 assert header['name_encoding']=='lean-name-key-v1'
 assert header['scope']=='complete-module' and not header['missing'] and not header['extensions'] and not header['initializers'] and not header['plugins'] and header['trustLevel']==0
 assert set(header['owned_declarations'])=={d['declaration'] for d in t['declarations']}
 assert shared['AEtherFlow.GRBenchmark.restProjector']==rows['AEtherFlow.GRBenchmark.restProjector']
 selected=[]
 for d in t['declarations']:
  typ=fc._leaf(d['elaborated_type'],'elaborated_type');row=rows[d['declaration']]
  old_type=json.loads((w/(d['declaration'].split('.')[-1]+'-type-round3.json')).read_text())
  assert {k:v for k,v in typ.items() if k!='serializer'}=={k:v for k,v in old_type.items() if k!='serializer'}
  assert row['kind']==d['declaration_kind']=='theorem' and row['origin']==d['module']=='AEtherFlow.GRBenchmark.RestSpace'
  assert typ['expression']==row['type'] and typ['universes']==row['universes'] and typ['serializer']==d['serializer']==env['serializer']
  binders=[];e=typ['expression']
  while e[0]=='forallE':binders.append(e[1]);e=e[3]
  assert len(binders)==9
  selected.append({'name':d['declaration'],'kind':row['kind'],'origin':row['origin'],'elaborated_type':d['elaborated_type'],'forall_binders':len(binders),'exact_export_type_match':True})
 axioms=sorted(name for name,row in rows.items() if row['kind']=='axiom');assert axioms==['Classical.choice','Quot.sound','propext','sorryAx']
 rec.question(json.loads((ROOT/assembly['question']['path']).read_text()))
 model=fc._leaf(assembly['source_model'],'source_model');fc._exact(model)
 assert model['scientific_domain']=='adopted_gr_benchmark' and model['assumptions']==t['assumptions'] and model['target_in_premises'] is False
 inventory=fc._leaf(assembly['native_inventory'],'native_inventory');fc._exact(inventory)
 assert inventory['native_trust']=='forbidden' and inventory['toolchain']==env['toolchain']
 for ar in t['assumptions']:
  a=json.loads((ROOT/ar['path']).read_text());rec.exact_refs(a)
record={'status':'lower_preparation_inspection_passed_pending_terminal_result','assembly':ref(str((w/'manager-assembly-round6.json').relative_to(ROOT))),'environment':assembly['environment'],'native_inventory':assembly['native_inventory'],'executions':observations,'output':run['output'],'declarations':len(rows),'selected_types':selected,'source_review':'Full unchanged shared definition/template/question/source-model/admissibility read. Exact real vector space and real bilinear g,c>0,g(u,u)=-c^2; P(v)=v+(g(u,v)/c^2)u; both specified conclusions. No symmetry/nondegeneracy/dimension/dynamics assumption or source recovery/foliation claim. Nine elaborated binders correspond to V,two required instances,g,c,u,v,hc,hu.','shared_definition':'Complete structural shared declaration equal in fresh shared and template exports.','axioms':axioms,'proof_status':'Unaccepted statement carriers with explicit sorryAx; no proof or model-existence acceptance.','native_trust_review_basis':'Current exact reviewed native/exporter/adapter/qualification owner evidence is verified542; inventory explicitly excludes compiler trust/native reduction/plugin mechanisms and documents pinned same-kernel replay limits.','owner_approvals_written':False,'native_commands_launched':False,'limitations':['Independent source/type preparation only.','Terminal result observed550; final exact preservation/discussion and genuine manager approval remain.','Original009 independent science/model/proof review, restored-between negatives and final production calibration remain pending.']}
save('projector-targets-lower-inspection-round6.json',record)
print(json.dumps({'status':record['status'],'inspection':ref(str((BASE/'projector-targets-lower-inspection-round6.json').relative_to(ROOT)))}))
