"""Finite recovery fixtures only; synthetic approvals/receipts grant no live authority."""
import test_snapshot_recovery as h
from pathlib import Path
import copy,hashlib,json,shutil,sys,unittest,fcntl,os
from datetime import datetime,timedelta,timezone
from unittest.mock import patch
class OwnerFixture(h.OrchestrationTests):
 def manager_data(self,aid):
  v=super().manager_data(aid);v['fit']['writes']=['.agents/skills/ontology/scripts','control_records/ontology','ontology-advanced.yaml'];return v
class PublisherTests(unittest.TestCase):
 backend_real=False
 def setUp(self):
  h.gs.preserve_imports(self);self.task=OwnerFixture();self.task.setUp();self.addCleanup(self.task.tearDown)
  self.task.event('stop.request',{'reason':'Isolated synthetic user stop.','action':'pause'});self.task.event('stop.finish',{'reason':'No fixture workers active.'})
  body=self.task.response_payload(self.task.state);body.update(actor=self.task.actor,execution_id=self.task.exec_id,generation=1,status_reason='Fixture-only user stop.')
  cp,r=self.task.run_cli('pause',self.task.state['task_id'],'--expected-revision',str(self.task.state['revision']),payload=body);self.assertEqual(cp.returncode,0,r)
  self.task.state=self.task.read_state(self.task.folder)
  h.gs.install_adapters=h.original_install
  try:self.root=h.gs.project(self.task.root,backend=self.backend_real)
  finally:h.gs.install_adapters=h.install
  self.stage=self.root/h.STAGE.relative_to(h.ROOT);self.stage.mkdir(parents=True)
  for name in ['publish_recovery.py','validate_installation.py']:shutil.copyfile(h.STAGE/name,self.stage/name)
  self.p=h.gs.load(self.stage/'publish_recovery.py','fixture_publisher');p=self.p;p.ROOT=self.root;p.ACTOR='/root/manager1';p.TASK=self.task.folder.relative_to(self.root).as_posix()+'/task.json';p.TASK_SHA=self.ref(p.TASK)['sha256'];p.TASK_IDENTITY={'task_id':self.task.state['task_id'],'execution_id':'execution1','generation':1,'assignment_id':'manager1'}
  (self.stage/'candidates').mkdir();(self.stage/'preimages').mkdir()
  self.write(self.stage/'plan.json',{'fixture_only':True,'status':'paused'});self.write(self.stage/'checkpoint.json',{'fixture_only':True,'task':self.ref(p.TASK)})
  self.write(self.root/'control_records/project-setup.json',{'fixture_only':True,'original_engine':self.ref(p.ENGINE)});self.write(self.root/p.LOCK,'')
  old=json.loads((self.root/p.CONFIG).read_bytes());old_boot=json.loads((self.root/old['profiles']['guards']['bootstrap']['path']).read_bytes())
  (self.stage/'preimages/ontology-advanced.yaml').write_bytes((self.root/p.CONFIG).read_bytes())
  shutil.copyfile(h.STAGE/'candidates/ontology_guards.py',self.stage/'candidates/ontology_guards.py')
  self.write(self.stage/'verification.json',{'status':'passed_staged_scope','candidate':self.ref(self.stage/'candidates/ontology_guards.py'),'fixture_only':True})
  nb={k:old_boot[k] for k in ['schema_version','status','contract','repair','adapters','setup']};nb.update(operation_id=p.OP,verification=self.ref(self.stage/'verification.json'),engine={'path':p.ENGINE,'sha256':self.ref(self.stage/'candidates/ontology_guards.py')['sha256']})
  self.write(self.stage/'candidates/bootstrap.json',nb);new=copy.deepcopy(old);new['profiles']['guards']['bootstrap']={'path':p.BOOT,'sha256':self.ref(self.stage/'candidates/bootstrap.json')['sha256']};self.write(self.stage/'candidates/ontology-advanced.yaml',new)
  changes=[{'path':dst,'expected_sha256':self.ref(dst)['sha256'] if (self.root/dst).exists() else None,'sha256':self.ref(self.stage/src)['sha256'],'candidate':self.ref(self.stage/src)} for dst,src in zip(p.DESTINATIONS,['candidates/ontology_guards.py','candidates/bootstrap.json','candidates/ontology-advanced.yaml'])]
  import ontology_guard_setup as setup
  with patch.object(setup,'_backend',return_value={'status':'conformant','context':{'fixture_only':True}}):
   pv=setup.preview_repair(self.root,operation_id=p.OP,changes=[{'path':c['path'],'expected_sha256':c['expected_sha256'],'sha256':c['sha256'],'content':(self.root/c['candidate']['path']).read_text()} for c in changes])
  self.write(self.stage/'preview.json',pv)
  core={'changes':changes,'task_boundary':self.ref(p.TASK),'plan_boundary':self.ref(self.stage/'plan.json'),'checkpoint':self.ref(self.stage/'checkpoint.json'),'verification':self.ref(self.stage/'verification.json'),'preview':self.ref(self.stage/'preview.json'),'preview_sha256':pv['preview_sha256']};self.write(self.stage/'manifest.json',core);p.CORE_SHA=self.ref(self.stage/'manifest.json')['sha256']
  state=self.task.state;request={'command':'orchestrate','project_root':str(self.root),'tasks_root':str(self.root/'Tasks'),'selector':state['task_id'],'expected_revision':state['revision'],'raw_payload':{'event':{'event_id':'fixture-resume','actor':p.ACTOR,'execution_id':'execution1','generation':1,'kind':'execution.resume','data':{'settings':state['orchestration']['settings'],'reason':'Fixture explicit resume.'}},'response':self.task.response_payload(state)}};self.write(self.stage/'resume-request.json',request)
  pre=[p.ENGINE,p.CONFIG,p.TASK,p.LOCK,'control_records/project-setup.json','SOUL.md','AGENTS.md','ROLE.md',old['profiles']['guards']['bootstrap']['path'],old['profiles']['guards']['adapters']['path']]
  self.m={'schema_version':1,'kind':'stopped_manager_guard_recovery','operation_id':p.OP,'project_root':str(self.root),'project_id':'example','core':self.ref(self.stage/'manifest.json'),'task':core['task_boundary'],'plan':core['plan_boundary'],'checkpoint':core['checkpoint'],'preconditions':[self.ref(x) for x in pre],'closure':[self.ref(self.stage/'verification.json'),core['preview']],'changes':changes,'verification':core['verification'],'publisher':self.ref(self.stage/'publish_recovery.py'),'validator':self.ref(self.stage/'validate_installation.py'),'request':self.ref(self.stage/'resume-request.json')}
  deps={r['path']:r for r in self.m['preconditions']}
  for reference in [*pv['inputs'].values(),*pv['governance']]:deps[reference['path']]=reference
  # Mocked preview has no backend filesystem inputs; real adapters still bind.
  pv['backend_context'].setdefault('inputs',{});pv['backend_context'].setdefault('helpers',{})
  import ontology_standards as standards
  pv['backend_context']['standards_profile_sha256']=self.ref('.agents/skills/ontology/profiles/standards-v1.json')['sha256']
  pv['backend_context']['contracts']={name:self.ref(standards.contract_asset(name))['sha256'] for name in ['rules/finite-profile-v1.json','shapes/ontology-v1.ttl']}
  selection=p.standards_selection(self.root,pv['backend_context']);self.m['standards_selection']=selection
  for reference in [selection['profile'],*selection['contracts'].values()]:deps[reference['path']]=reference
  from ontology_guards import digest as gd
  pc=dict(pv);pc.pop('preview_sha256');pv['preview_sha256']=gd(pc);self.write(self.stage/'preview.json',pv)
  core['preview']=self.ref(self.stage/'preview.json');core['preview_sha256']=pv['preview_sha256'];self.write(self.stage/'manifest.json',core);p.CORE_SHA=self.ref(self.stage/'manifest.json')['sha256'];self.m['core']=self.ref(self.stage/'manifest.json');self.m['closure']=[self.ref(self.stage/'verification.json'),core['preview']]
  adapters=json.loads((self.root/old['profiles']['guards']['adapters']['path']).read_bytes())
  for family in adapters['families'].values():
   for adapter in family:deps[adapter['path']]={k:adapter[k] for k in ('path','sha256')}
  self.m['preconditions']=list(deps.values())
  self.mpath=p.STAGE_REL+'/installation-manifest.json';self.write(self.root/self.mpath,self.m);mhash=self.ref(self.mpath)['sha256']
  self.write(self.stage/'proposal.md','Synthetic fixture proposal. No live approval.')
  approval={'schema_version':1,'kind':'explicit_user_exception_approval','decision':'approved','user_text':'Synthetic fixture approval only.','proposal':self.ref(self.stage/'proposal.md'),'manifest_sha256':mhash,'publisher_sha256':self.m['publisher']['sha256']};self.write(self.stage/'approval.json',approval)
  review={'schema_version':1,'reviewer':'/root','manifest_sha256':mhash,'publisher_sha256':self.m['publisher']['sha256'],'validator_sha256':self.m['validator']['sha256'],'proposal':self.ref(self.stage/'proposal.md'),'decision':'accepted'};self.write(self.stage/'review.json',review)
  now=datetime.now(timezone.utc);self.grant={'schema_version':1,'kind':'stopped_manager_guard_recovery_authorization','operation_id':p.OP,'project_root':str(self.root),'project_id':'example','manifest_sha256':mhash,'publisher_sha256':self.m['publisher']['sha256'],'actor_id':p.ACTOR,'actor_kind':'manager','observed_at':now.isoformat(),'expires_at':(now+timedelta(minutes=5)).isoformat(),'native_receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':p.ACTOR,'agent_status':'running'}]}},'scope':[*p.DESTINATIONS,p.INTENT,p.RECEIPT],'task':{**self.m['task'],**p.TASK_IDENTITY},'proposal':self.ref(self.stage/'proposal.md'),'user_approval':self.ref(self.stage/'approval.json'),'technical_review':self.ref(self.stage/'review.json')}
  self.real_fresh=p.fresh_check
  if not self.backend_real:
   self.fake_backend=patch.object(p,'backend',return_value={'status':'conformant','fixture_only':True});self.fake_backend.start();self.addCleanup(self.fake_backend.stop)
   self.fake_fresh=patch.object(p,'fresh_check',return_value={'status':'passed','manifest_sha256':mhash,'engine_sha256':changes[0]['sha256'],'validator_sha256':self.m['validator']['sha256'],'fixture_only':True});self.mock_fresh=self.fake_fresh.start();self.addCleanup(self.fake_fresh.stop)
  self.before={name:self.ref(name)['sha256'] if (self.root/name).exists() else None for name in [*p.DESTINATIONS,p.INTENT,p.RECEIPT]}
 def write(self,path,value):
  path.parent.mkdir(parents=True,exist_ok=True);path.write_text(value if isinstance(value,str) else json.dumps(value,sort_keys=True,indent=2)+'\n')
 def ref(self,path):
  q=path if isinstance(path,Path) else self.root/path;return {'path':q.relative_to(self.root).as_posix(),'sha256':hashlib.sha256(q.read_bytes()).hexdigest()}
 def run_apply(self,**kwargs):return self.p.apply(self.root,self.mpath,self.grant,**kwargs)
 def test_interruptions_preserve_exact_intent_order_and_recover(self):
  for label in ['before_intent','after_intent','after_bootstrap','after_engine','after_config','before_receipt','after_receipt']:
   with self.subTest(label=label):
    with self.assertRaises(self.p.RecoveryError) as e:self.run_apply(fail_after=label)
    self.assertEqual(str(e.exception),'fixture_interruption:'+label)
    if label in ['before_intent','after_intent','after_bootstrap','after_engine']:self.assertEqual(self.ref(self.p.CONFIG)['sha256'],self.before[self.p.CONFIG])
    # Actual flock is released even on each raised interruption.
    with (self.root/self.p.LOCK).open('rb') as f:fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
  first=self.run_apply();self.assertEqual(first,self.run_apply());self.assertEqual(self.ref(self.p.TASK),self.m['task']);self.assertEqual(first['setup_maintenance']['preserved_setup_receipt'],self.ref('control_records/project-setup.json'))
 def test_unknown_bytes_symlink_and_hardlink_reject_before_intent(self):
  q=self.root/self.p.ENGINE;raw=q.read_bytes();q.write_bytes(raw+b'\n')
  with self.assertRaises(Exception):self.run_apply()
  q.write_bytes(raw);q.unlink();q.symlink_to(self.stage/'candidates/ontology_guards.py')
  with self.assertRaises(Exception):self.run_apply()
  q.unlink();q.write_bytes(raw);os.link(q,self.stage/'alias.py')
  with self.assertRaises(Exception):self.run_apply()
  self.assertFalse((self.root/self.p.INTENT).exists())
 def test_approval_review_proposal_expiry_and_running_child_reject(self):
  for name in ['proposal.md','approval.json','review.json']:
   q=self.stage/name;raw=q.read_bytes();q.write_bytes(raw+b'\n')
   with self.assertRaises(Exception):self.run_apply()
   q.write_bytes(raw)
  prior=self.grant['expires_at'];self.grant['expires_at']=(datetime.now(timezone.utc)-timedelta(seconds=1)).isoformat()
  with self.assertRaises(Exception):self.run_apply()
  self.grant['expires_at']=prior;self.grant['native_receipt']['result']['agents'].append({'agent_name':self.p.ACTOR+'/worker','agent_status':'running'})
  with self.assertRaises(Exception):self.run_apply()
  self.assertFalse((self.root/self.p.INTENT).exists())
 def test_task_plan_drift_and_existing_locks_hold(self):
  for path in [self.m['task']['path'],self.m['plan']['path']]:
   q=self.root/path;raw=q.read_bytes();q.write_bytes(raw+b'\n')
   with self.assertRaises(Exception):self.run_apply()
   q.write_bytes(raw)
  lock=self.root/'Tasks/.locks/catalog.lock';lock.mkdir(parents=True)
  with self.assertRaises(Exception):self.run_apply()
  lock.rmdir()
  with (self.root/self.p.LOCK).open('rb') as f:
   fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
   with self.assertRaises(Exception):self.run_apply()
  self.assertFalse((self.root/self.p.INTENT).exists())
 def test_post_validator_task_and_manifest_and_staged_drift(self):
  for path in [self.p.TASK,self.mpath,self.m['verification']['path']]:
   q=self.root/path;raw=q.read_bytes()
   def drift(*args):q.write_bytes(raw+b'\n');return self.mock_fresh.return_value
   self.mock_fresh.side_effect=drift
   with self.assertRaises(Exception):self.run_apply()
   self.assertFalse((self.root/self.p.RECEIPT).exists());q.write_bytes(raw)
  self.mock_fresh.side_effect=None;self.run_apply()
 def test_post_validator_expiry_is_not_receipted(self):
  def expire(*args):self.grant['expires_at']=(datetime.now(timezone.utc)-timedelta(seconds=1)).isoformat();return self.mock_fresh.return_value
  self.mock_fresh.side_effect=expire
  with self.assertRaises(Exception):self.run_apply()
  self.assertFalse((self.root/self.p.RECEIPT).exists())
 def test_intent_preimage_or_scope_tamper_cannot_resume(self):
  with self.assertRaises(Exception):self.run_apply(fail_after='after_intent')
  q=self.root/self.p.INTENT;raw=q.read_bytes();d=json.loads(raw);d['preimages'][self.p.ENGINE]='forged';self.write(q,d)
  with self.assertRaises(Exception):self.run_apply()
  q.write_bytes(raw);self.grant['scope']=self.grant['scope'][:-1]
  with self.assertRaises(Exception):self.run_apply()
  self.assertFalse((self.root/self.p.RECEIPT).exists())
 def test_late_adapter_drift_and_missing_dependency_reject(self):
  dep='.agents/skills/memory/scripts/memory_capture.py'
  full=(self.root/self.mpath).read_bytes();bad=copy.deepcopy(self.m);bad['preconditions']=[r for r in bad['preconditions'] if r['path']!=dep];self.write(self.root/self.mpath,bad)
  with self.assertRaises(self.p.RecoveryError) as e:self.p.manifest(self.root,self.mpath)
  self.assertEqual(str(e.exception),'required_dependency_missing');(self.root/self.mpath).write_bytes(full)
  q=self.root/dep;raw=q.read_bytes()
  def drift(*args):q.write_bytes(raw+b'\n');return self.mock_fresh.return_value
  self.mock_fresh.side_effect=drift
  with self.assertRaises(self.p.RecoveryError) as e:self.run_apply()
  self.assertEqual(str(e.exception),'reference_changed');self.assertFalse((self.root/self.p.RECEIPT).exists())
 def test_new_higher_priority_contract_after_validation_rejects(self):
  reference=self.m['standards_selection']['contracts']['rules/finite-profile-v1.json']
  target=self.root/'.agents/ONTOLOGY-depo/rules/finite-profile-v1.json'
  def switch(*args):
   target.parent.mkdir(parents=True);target.write_bytes((self.root/reference['path']).read_bytes());return self.mock_fresh.return_value
  self.mock_fresh.side_effect=switch
  with self.assertRaises(self.p.RecoveryError) as e:self.run_apply()
  self.assertEqual(str(e.exception),'standards_selection_changed');self.assertFalse((self.root/self.p.RECEIPT).exists())
 def test_fresh_failure_and_timeout_keep_actual_bounded_diagnostics(self):
  import subprocess
  outcome=subprocess.CompletedProcess(['fixture'],2,stdout=b'actual stdout',stderr=b'actual diagnostic')
  with patch.object(self.p.subprocess,'run',return_value=outcome):
   with self.assertRaises(self.p.RecoveryError) as e:self.real_fresh(self.root,self.mpath,self.m)
  self.assertEqual(e.exception.code,'fresh_validation_failed');self.assertEqual(e.exception.details['returncode'],2);self.assertEqual(e.exception.details['stderr']['text'],'actual diagnostic')
  with patch.object(self.p.subprocess,'run',side_effect=subprocess.TimeoutExpired(['fixture'],60,output=b'partial',stderr=b'timed')):
   with self.assertRaises(self.p.RecoveryError) as e:self.real_fresh(self.root,self.mpath,self.m)
  self.assertEqual(e.exception.code,'fresh_validation_timeout');self.assertEqual(e.exception.details['stdout']['text'],'partial')
if __name__=='__main__':
 result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(PublisherTests));raise SystemExit(not result.wasSuccessful())
