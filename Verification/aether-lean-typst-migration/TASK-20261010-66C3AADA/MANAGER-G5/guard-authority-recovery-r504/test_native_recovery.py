"""Finite publisher recovery fixtures. No fixture native receipt is real authority."""
import test_snapshot_recovery as h
from pathlib import Path
import copy,hashlib,importlib.util,json,shutil,sys,unittest
from datetime import datetime,timedelta,timezone
from unittest.mock import patch

class OwnerFixture(h.OrchestrationTests):
    def manager_data(self,aid):
        value=super().manager_data(aid)
        value['fit']['writes']=['.agents/skills/ontology/scripts','control_records/ontology','ontology-advanced.yaml']
        return value

class PublisherTests(unittest.TestCase):
    def setUp(self):
        h.gs.preserve_imports(self)
        self.task=OwnerFixture();self.task.setUp();self.addCleanup(self.task.tearDown)
        h.gs.install_adapters=h.original_install
        try:self.root=h.gs.project(self.task.root,backend=False)
        finally:h.gs.install_adapters=h.install
        self.stage=self.root/h.STAGE.relative_to(h.ROOT);self.stage.mkdir(parents=True)
        for name in ['native_recovery.py','validate_installation.py']:
            shutil.copyfile(h.STAGE/name,self.stage/name)
        self.p=h.gs.load(self.stage/'native_recovery.py','fixture_native_recovery')
        p=self.p;p.ROOT=self.root;p.ACTOR='/root/manager1';p.TASK=self.task.folder.relative_to(self.root).as_posix()+'/task.json'
        p.TASK_SHA=self.ref(p.TASK)['sha256'];p.TASK_IDENTITY={'task_id':self.task.state['task_id'],'execution_id':'execution1','generation':1,'assignment_id':'manager1'}
        (self.stage/'candidates').mkdir();(self.stage/'preimages').mkdir()
        self.write(self.stage/'proposal.md','Fixture-only proposed native recovery.');p.PROPOSAL=self.ref(self.stage/'proposal.md')['sha256']
        self.write(self.stage/'plan.json',{'fixture_only':True})
        self.write(self.root/'control_records/project-setup.json',{'fixture_only':True,'original_engine':self.ref(p.ENGINE)})
        old=json.loads((self.root/p.CONFIG).read_text());old_boot=json.loads((self.root/old['profiles']['guards']['bootstrap']['path']).read_text())
        (self.stage/'preimages/ontology-advanced.yaml').write_bytes((self.root/p.CONFIG).read_bytes())
        (self.stage/'candidates/ontology_guards.py').write_bytes((h.STAGE/'candidates/ontology_guards.py').read_bytes())
        self.write(self.stage/'verification.json',{'status':'passed','engine_sha256':self.ref(self.stage/'candidates/ontology_guards.py')['sha256'],'references':[],'fixture_only':True,'note':'Synthetic verification marker for publisher mechanics, not actual engine qualification.'})
        new_boot={k:old_boot[k] for k in ['schema_version','status','contract','repair','adapters','setup']};new_boot.update(operation_id=p.OP,verification=self.ref(self.stage/'verification.json'),engine={'path':p.ENGINE,'sha256':self.ref(self.stage/'candidates/ontology_guards.py')['sha256']})
        self.write(self.stage/'candidates/bootstrap.json',new_boot)
        new=copy.deepcopy(old);new['profiles']['guards']['bootstrap']={'path':p.BOOT,'sha256':self.ref(self.stage/'candidates/bootstrap.json')['sha256']};self.write(self.stage/'candidates/ontology-advanced.yaml',new)
        pre=[p.ENGINE,p.CONFIG,p.TASK,'control_records/project-setup.json','SOUL.md','AGENTS.md','ROLE.md',old['profiles']['guards']['bootstrap']['path'],old['profiles']['guards']['adapters']['path']]
        self.m={'schema_version':1,'kind':'exceptional_native_guard_recovery','operation_id':p.OP,'project_root':str(self.root),'project_id':'example','proposal':self.ref(self.stage/'proposal.md'),'task':self.ref(p.TASK),'plan':self.ref(self.stage/'plan.json'),'preconditions':[self.ref(x) for x in pre],'changes':[{'path':dst,'expected_sha256':self.ref(dst)['sha256'] if (self.root/dst).exists() else None,'content':self.ref(self.stage/src)} for dst,src in zip(p.DESTINATIONS,['candidates/ontology_guards.py','candidates/bootstrap.json','candidates/ontology-advanced.yaml'])],'verification':self.ref(self.stage/'verification.json'),'publisher':self.ref(self.stage/'native_recovery.py'),'validator':self.ref(self.stage/'validate_installation.py')}
        self.mpath=(self.stage/'manifest.json').relative_to(self.root).as_posix();self.write(self.root/self.mpath,self.m);mhash=self.ref(self.mpath)['sha256']
        review={'schema_version':1,'reviewer':'/root','manifest_sha256':mhash,'publisher_sha256':self.m['publisher']['sha256'],'decision':'accepted'};self.write(self.stage/'review.json',review)
        now=datetime.now(timezone.utc);self.grant={'schema_version':1,'kind':'exceptional_native_guard_recovery_authorization','operation_id':p.OP,'project_root':str(self.root),'project_id':'example','proposal_sha256':p.PROPOSAL,'manifest_sha256':mhash,'publisher_sha256':self.m['publisher']['sha256'],'actor_id':p.ACTOR,'actor_kind':'manager','observed_at':now.isoformat(),'expires_at':(now+timedelta(minutes=5)).isoformat(),'native_receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':p.ACTOR,'agent_status':'running'},*({'agent_name':a,'agent_status':'completed'} for a in ['/root/migration_manager_g5/projector_a','/root/migration_manager_g5/projector_b'])]}},'scope':[*p.DESTINATIONS,p.INTENT,p.RECEIPT],'task':{**self.m['task'],**p.TASK_IDENTITY},'technical_review':self.ref(self.stage/'review.json')}
        self.fake_backend=patch.object(p,'backend',return_value={'status':'conformant','fixture_only':True});self.fake_backend.start();self.addCleanup(self.fake_backend.stop)
        self.fake_fresh=patch.object(p,'fresh_check',return_value={'status':'passed','manifest_sha256':mhash,'fixture_only':True});self.mock_fresh=self.fake_fresh.start();self.addCleanup(self.fake_fresh.stop)
        self.before={name:self.ref(name)['sha256'] if (self.root/name).exists() else None for name in [*p.DESTINATIONS,p.INTENT,p.RECEIPT]}
    def write(self,path,value):
        path.parent.mkdir(parents=True,exist_ok=True);path.write_text(value if isinstance(value,str) else json.dumps(value,sort_keys=True,indent=2)+'\n')
    def ref(self,path):
        q=path if isinstance(path,Path) else self.root/path
        return {'path':q.relative_to(self.root).as_posix(),'sha256':hashlib.sha256(q.read_bytes()).hexdigest()}
    def run_apply(self,**kwargs):return self.p.apply(self.root,self.mpath,self.grant,**kwargs)
    def test_all_interruptions_recover_companion_last_and_idempotently(self):
        # Single fixture walks every actual write boundary, preserving one intent.
        for label in ['before_intent','after_intent','after_1','after_2','after_3','before_receipt']:
            with self.subTest(label=label):
                with self.assertRaises(self.p.RecoveryError) as e:self.run_apply(fail_after=label)
                self.assertEqual(str(e.exception),'fixture_interruption:'+label)
                if label in ['before_intent','after_intent','after_1','after_2']:
                    self.assertEqual(self.ref(self.p.CONFIG)['sha256'],self.before[self.p.CONFIG])
                self.assertFalse((self.root/self.p.RECEIPT).exists())
        first=self.run_apply();second=self.run_apply();self.assertEqual(first,second)
        self.assertEqual(first['setup_maintenance']['status'],'engine_delta_not_reconciled_by_setup_owner')
        self.assertEqual(self.ref('control_records/project-setup.json'),first['setup_maintenance']['preserved_setup_receipt'])
    def test_unknown_preimage_and_symlink_rejected_before_intent(self):
        q=self.root/self.p.ENGINE;raw=q.read_bytes();q.write_bytes(raw+b'\n')
        with self.assertRaises(Exception):self.run_apply()
        q.write_bytes(raw);q.unlink();q.symlink_to(self.stage/'candidates/ontology_guards.py')
        with self.assertRaises(Exception):self.run_apply()
        self.assertFalse((self.root/self.p.INTENT).exists())
    def test_stale_task_expired_grant_and_changed_review_rejected(self):
        old=self.grant['expires_at'];self.grant['expires_at']=(datetime.now(timezone.utc)-timedelta(seconds=1)).isoformat()
        with self.assertRaises(Exception):self.run_apply()
        self.grant['expires_at']=old
        q=self.root/self.p.TASK;raw=q.read_bytes();q.write_bytes(raw+b'\n')
        with self.assertRaises(Exception):self.run_apply()
        q.write_bytes(raw);self.write(self.stage/'review.json',{'decision':'not_accepted'})
        with self.assertRaises(Exception):self.run_apply()
        self.assertFalse((self.root/self.p.INTENT).exists())
    def test_known_task_lock_and_pending_transaction_are_held(self):
        lock=self.root/'Tasks/.locks/catalog.lock';lock.mkdir(parents=True)
        with self.assertRaises(Exception):self.run_apply()
        lock.rmdir();tmp=self.root/'Tasks/.tmp/unclassified';tmp.parent.mkdir(exist_ok=True);tmp.write_text('pending')
        with self.assertRaises(Exception):self.run_apply()
        self.assertFalse((self.root/self.p.INTENT).exists())
    def test_current_authority_rechecked_after_fresh_validation(self):
        def change(*args):
            p=self.root/self.p.TASK;p.write_bytes(p.read_bytes()+b'\n');return {'status':'passed','manifest_sha256':self.grant['manifest_sha256'],'fixture_only':True}
        self.mock_fresh.side_effect=change
        with self.assertRaises(Exception):self.run_apply()
        self.assertTrue((self.root/self.p.INTENT).exists());self.assertFalse((self.root/self.p.RECEIPT).exists())
    def test_manifest_and_staged_closure_drift_are_held(self):
        raw=(self.root/self.mpath).read_bytes()
        (self.root/self.mpath).write_bytes(raw+b'\n')
        with self.assertRaises(Exception):self.run_apply()
        (self.root/self.mpath).write_bytes(raw)
        def drift(*args):
            p=self.stage/'verification.json';p.write_bytes(p.read_bytes()+b'\n')
            return {'status':'passed','manifest_sha256':self.grant['manifest_sha256'],'fixture_only':True}
        self.mock_fresh.side_effect=drift
        with self.assertRaises(Exception):self.run_apply()
        self.assertFalse((self.root/self.p.RECEIPT).exists())
    def test_manifest_drift_during_fresh_validation_is_held(self):
        def drift(*args):
            p=self.root/self.mpath;p.write_bytes(p.read_bytes()+b'\n')
            return {'status':'passed','manifest_sha256':self.ref(p)['sha256'],'fixture_only':True}
        self.mock_fresh.side_effect=drift
        with self.assertRaises(self.p.RecoveryError) as e:self.run_apply()
        self.assertEqual(str(e.exception),'fresh_manifest_changed')
        self.assertFalse((self.root/self.p.RECEIPT).exists())
    def test_intent_preimage_tampering_cannot_recover(self):
        with self.assertRaises(self.p.RecoveryError):self.run_apply(fail_after='after_intent')
        q=self.root/self.p.INTENT;d=json.loads(q.read_text());d['preimages'][self.p.ENGINE]='forged';self.write(q,d)
        with self.assertRaises(self.p.RecoveryError):self.run_apply()
        self.assertFalse((self.root/self.p.RECEIPT).exists())

if __name__=='__main__':
    r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(PublisherTests));raise SystemExit(not r.wasSuccessful())
