"""Isolated candidate tests. Fixture actors/receipts are not native authority."""
from pathlib import Path
import copy, hashlib, importlib.util, json, os, shutil, sys, tempfile, unittest
from unittest.mock import patch
STAGE=Path(__file__).resolve().parent
ROOT=STAGE.parents[4]
sys.dont_write_bytecode=True
os.environ['PYTHONDONTWRITEBYTECODE']='1'
tempfile.tempdir=str(STAGE/'fixtures')
os.environ['TMPDIR']=str(STAGE/'fixtures')
sys.path[:0]=[str(ROOT/'.agents/skills/ontology/scripts'),str(ROOT/'.agents/skills/ontology/tests'),str(ROOT/'.agents/skills/agent-task/tests')]
import guard_support as gs
original_install=gs.install_adapters
def install(root):
    original_install(root)
    shutil.copyfile(STAGE/'candidates/ontology_guards.py',root/'.agents/skills/ontology/scripts/ontology_guards.py')
gs.install_adapters=install
from test_orchestration_state import OrchestrationTests

def make_fixture(backend=False):
    task=OrchestrationTests();task.setUp();task.define('complex',False);task.assign('solver1','solver1')
    root=gs.project(task.root,backend=backend)
    guards=__import__('ontology_guards')
    return task,root,guards

class SnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.task,cls.template,_=make_fixture()
    @classmethod
    def tearDownClass(cls):cls.task.tearDown()
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)/'project';shutil.copytree(self.template,self.root)
        for n in list(sys.modules):
            if n.startswith('ontology_'):del sys.modules[n]
        sys.path.insert(0,str(self.root/'.agents/skills/ontology/scripts'))
        self.g=__import__('ontology_guards');self.folder=next((self.root/'Tasks').glob('Task-*'))
        self.work=self.folder/'artifacts/orchestration/work';self.solver=self.work/'solver1';self.solver.mkdir(parents=True,exist_ok=True)
    def snap(self,extra=()):return self.g._snapshot(self.root,['Tasks',*extra],task_store=True)
    def relative(self,p):return p.relative_to(self.root).as_posix()
    def test_large_recognized_work_pruned_explicit_leaf_retained(self):
        big=self.solver/'bulk.bin'
        with big.open('wb') as h:h.truncate(256*1024*1024)
        small=self.solver/'selected.txt';small.write_text('selected')
        before=self.snap([self.relative(small)]);self.assertNotIn(self.relative(big),before);self.assertIn(self.relative(small),before)
        with self.assertRaises(self.g.GuardError) as e:self.snap([self.relative(big)])
        self.assertEqual(e.exception.code,'guard_resource_limit')
        small.write_text('changed');self.assertNotEqual(before,self.snap([self.relative(small)]))
    def test_canonical_registered_history_and_unknown_members_bound(self):
        before=self.snap()
        for q in [self.folder/'TASK.md',next((self.folder/'responses').glob('*.md'))]:
            raw=q.read_bytes();q.write_bytes(raw+b'\n');self.assertNotEqual(before,self.snap());q.write_bytes(raw)
        registered=self.folder/'artifacts/orchestration/extra.txt';registered.write_text('hash me');self.assertIn(self.relative(registered),self.snap())
        unknown=self.work/'UNREGISTERED';unknown.mkdir();self.assertNotEqual(before,self.snap())
        unknown.joinpath('bulk.bin').write_bytes(b'x')
        self.assertIn(self.relative(unknown/'bulk.bin'),self.snap())
    def test_symlink_work_parent_member_and_selected_leaf_rejected(self):
        for q in [self.work/'ALIAS',self.solver/'selected.txt']:
            q.symlink_to(self.root/'SOUL.md')
            with self.assertRaises(self.g.GuardError):self.snap([self.relative(q)])
            q.unlink()
        shutil.rmtree(self.solver);self.solver.symlink_to(self.root,target_is_directory=True)
        with self.assertRaises(self.g.GuardError):self.snap()
    def test_sys4ai_exception_preserved(self):
        p=self.root/'inventory/.sys4ai/evidence.txt';p.parent.mkdir(parents=True);p.write_text('yes')
        self.assertIn('inventory/.sys4ai/evidence.txt',self.g._snapshot(self.root,['inventory']))
    def test_disabled_profile_does_not_inspect_arguments(self):
        p=self.root/'ontology-advanced.yaml';d=json.loads(p.read_text());d['profiles']['guards']={'enabled':False};p.write_text(json.dumps(d))
        decision=self.g.Decision(self.root,'task','response_transaction',{'input_file':'x'*4097},[])
        self.assertIsNone(decision.selected)
    def test_malformed_task_rejected(self):
        (self.folder/'task.json').write_text('{"generation":1}')
        with self.assertRaises(self.g.GuardError) as e:self.snap()
        self.assertEqual(e.exception.code,'guard_task_authority')
    def test_parsed_record_is_exact_hashed_record(self):
        original=self.g.importlib.util.module_from_spec
        def wrapped(spec):
            module=original(spec)
            if spec.name=='_guard_task_snapshot_reader':
                loader=spec.loader;execute=loader.exec_module
                def load(m):
                    execute(m);read=m.read_task_json
                    def altered(folder):
                        state,text=read(folder);return state,text+'\n'
                    m.read_task_json=altered
                loader.exec_module=load
            return module
        with patch.object(self.g.importlib.util,'module_from_spec',side_effect=wrapped):
            with self.assertRaises(self.g.GuardError) as e:self.snap()
        self.assertEqual(e.exception.code,'guard_stale')
    def test_canonical_preclassification_uses_aggregate_budget(self):
        owner=gs.load(self.root/'.agents/skills/agent-task/scripts/task_state.py','aggregate_fixture_task_owner')
        with patch('ontology_standards.validate',return_value={'status':'conformant','complete':True,'context':{'fixture':'mock'}}):
            owner.command_new(self.root,self.root/'Tasks',{'name':'Another fixture','description':'Second independently valid canonical record for aggregate accounting.','definition_of_done':['Fixture only.']})
        sizes=[p.stat().st_size for p in (self.root/'Tasks').glob('*/task.json')]
        self.assertEqual(len(sizes),2)
        bound=max(sizes)+1;self.assertTrue(all(n<bound for n in sizes));self.assertGreater(sum(sizes),bound)
        with patch.object(self.g,'MAX_BYTES',bound):
            with self.assertRaises(self.g.GuardError) as e:self.snap()
        self.assertEqual(e.exception.code,'guard_resource_limit')
    def test_explicit_work_input_survives_own_target_filter_and_deletion(self):
        p=self.solver/'input.txt';p.write_text('before')
        with patch('ontology_standards.validate',return_value={'status':'conformant','complete':True,'context':{'fixture':'mock'}}):
            d=self.g.begin_action(self.root,'task','response_transaction',{'input_file':self.relative(p)},['Tasks'],_observed={'input_type':'task-response_transaction-request','input_valid':True,'requested_paths':['Tasks']})
            d.lock_checked=True;p.unlink()
            with self.assertRaises(self.g.GuardError) as e:d.recheck(targets=False)
        self.assertEqual(e.exception.code,'guard_stale')
    def test_valid_task_generation_staleness(self):
        with patch('ontology_standards.validate',return_value={'status':'conformant','complete':True,'context':{'fixture':'mock'}}):
            d=self.g.begin_action(self.root,'memory','transact',{},['MEMORY'],_observed={'input_type':'memory-transact-request','input_valid':True,'requested_paths':['MEMORY']})
            p=self.folder/'task.json';state=json.loads(p.read_text())
            owner=gs.load(self.root/'.agents/skills/agent-task/scripts/task_state.py','snapshot_fixture_task_owner')
            event={'event_id':'snapshot-generation-two','actor':'/root','execution_id':'execution1','generation':1,'kind':'manager.replace','data':{'reason':'Isolated fixture generation replacement; no native authority claimed.','user_authorized':True,'observations':[{'assignment_id':aid,'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':native,'agent_status':'completed'}]}},'changes':[]} for aid,native in [('manager1','/root/manager1'),('solver1','/root/manager1/solver1')]]}}
            response={'work_completed':['Fixture transition'],'verification_evidence':['Synthetic isolated fixture only.'],'user_response_summary':'Fixture','current_summary':'Fixture','next_step':'Fixture continuation','blockers':[],'open_questions':[],'relevant_files':[]}
            result=owner.response_transaction('orchestrate',self.root,self.root/'Tasks',state['task_id'],state['revision'],{'event':event,'response':response})
            self.assertEqual(result['status'],'recorded');self.assertEqual(json.loads(p.read_text())['orchestration']['generation'],2)
            self.assertEqual(owner.validate_task_folder(self.folder)[1],[])
            with self.assertRaises(self.g.GuardError) as e:d.recheck(targets=False)
        self.assertEqual(e.exception.code,'guard_stale')

if __name__=='__main__':
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(SnapshotTests))
    raise SystemExit(not result.wasSuccessful())
