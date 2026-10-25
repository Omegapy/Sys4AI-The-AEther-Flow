"""Actual isolated Task fixtures; no real native authority or live mutation."""
import test_snapshot_recovery as h
import unittest,json,shutil,importlib.util,sys
from unittest.mock import patch
class RegisteredTests(h.SnapshotTests):
 @classmethod
 def setUpClass(cls):
  t=h.OrchestrationTests();t.setUp();t.define('complex',False);t.assign('solver1','solver1');t.assign('solver2','solver2');t.artifact('solver1','registered1');t.artifact('solver2','registered2')
  cls.task=t;cls.template=h.gs.project(t.root,backend=False)
 def test_unchanged_snapshot_equals_preimage(self):
  old=h.gs.load(h.STAGE/'preimage.py','snapshot_preimage')
  self.assertEqual(old._snapshot(self.root,['Tasks'],task_store=True),self.snap())
 def test_registered_artifact_cannot_hide_under_either_prefix(self):
  p=self.folder/'task.json';raw=p.read_bytes();state=json.loads(raw)
  owner=h.gs.load(self.root/'.agents/skills/agent-task/scripts/task_state.py','registered_fixture_owner')
  for aid in ('solver1','solver2'):
   with self.subTest(aid=aid):
    modified=json.loads(raw);modified['orchestration']['artifacts']['registered1']['path']='artifacts/orchestration/work/'+aid+'/registered1.txt'
    text=owner.task_json_text(owner.canonical_state(modified),self.folder);p.write_text(text)
    self.assertEqual(owner.validate_state_shape(modified,self.folder,text),[])
    with self.assertRaises(self.g.GuardError) as e:self.snap()
    self.assertEqual(e.exception.code,'guard_scope');p.write_bytes(raw)
 def test_registered_symlink_fails_after_initial_path_inspection(self):
  state=json.loads((self.folder/'task.json').read_bytes());target=self.folder/state['orchestration']['artifacts']['registered1']['path'];raw=target.read_bytes()
  original=self.g.checked_path;seen=[0]
  def later_alias(root,value):
   answer=original(root,value)
   if value==self.relative(target):
    seen[0]+=1
    if seen[0]==1:target.unlink();target.symlink_to(self.root/'SOUL.md')
   return answer
  try:
   with patch.object(self.g,'checked_path',side_effect=later_alias):
    with self.assertRaises(self.g.GuardError) as e:self.snap()
   self.assertEqual(e.exception.code,'guard_scope')
  finally:
   if target.is_symlink():target.unlink()
   target.write_bytes(raw)
 def test_no_cache_between_invocations(self):
  before=self.snap();state=json.loads((self.folder/'task.json').read_bytes());p=self.folder/state['orchestration']['artifacts']['registered2']['path'];p.write_bytes(p.read_bytes()+b'changed')
  self.assertNotEqual(before,self.snap())
if __name__=='__main__':
 suite=unittest.TestSuite([unittest.defaultTestLoader.loadTestsFromTestCase(h.SnapshotTests),*[RegisteredTests(name) for name in RegisteredTests.__dict__ if name.startswith('test_')]])
 result=unittest.TextTestRunner(verbosity=2).run(suite);raise SystemExit(not result.wasSuccessful())
