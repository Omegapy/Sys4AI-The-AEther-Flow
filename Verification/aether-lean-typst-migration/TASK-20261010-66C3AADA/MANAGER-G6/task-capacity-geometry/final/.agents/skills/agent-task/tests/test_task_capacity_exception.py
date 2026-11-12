"""Selected-policy checks using an exact retained preimage and isolated writes only."""
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('capacity_test_owner', SKILL/'scripts/task_state.py')
owner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(owner)
EVIDENCE = Path(os.environ.get('AETHER_CAPACITY_EVIDENCE', SKILL.parents[2]/'Verification/aether-initialization/task-capacity-maintenance')).resolve()
REL = Path('Tasks')/owner.CAPACITY_TASK_FOLDER/'task.json'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


class SelectedCapacityTests(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory(dir=EVIDENCE, prefix='isolated-')
        self.addCleanup(self.scratch.cleanup)
        self.root = Path(self.scratch.name)
        (self.root/'project.json').write_bytes((EVIDENCE/'original/project.json').read_bytes())
        self.folder = self.root/REL.parent
        self.folder.mkdir(parents=True)
        self.raw = (EVIDENCE/'original'/REL).read_bytes()
        (self.folder/'task.json').write_bytes(self.raw)
        self.state = json.loads(self.raw)

    def rejected(self, code, function, *args):
        with self.assertRaises(owner.TaskError) as failure:
            function(*args)
        self.assertEqual(failure.exception.code, code)

    def descendant(self):
        state = copy.deepcopy(self.state)
        state['revision'] += 1
        return state

    def intent(self):
        planned = self.descendant()
        return dict(schema_version=2, task_id=planned['task_id'],
                    actor=planned['orchestration']['writer'], execution_id=planned['orchestration']['execution_id'],
                    generation=1, expected_revision=244, planned_state=planned,
                    pre_state_sha256=sha(self.raw), post_state_sha256=sha(owner.task_json_text(planned, self.folder).encode()),
                    response_content='')

    def test_exact_preimage_and_fixed_encoding(self):
        state, raw = owner.read_task_json(self.folder)
        self.assertEqual(sha(self.raw), 'dfd67b3b6d8f57709e1864cc31e9259c8b4a108e27ddb90568fde6eaabea2eb6')
        self.assertEqual(len(self.raw), 994930)
        self.assertEqual(len(owner.json_text(state).encode()), 1335030)
        self.assertEqual(owner.task_json_text(owner.canonical_state(state), self.folder).encode(), self.raw)
        self.assertEqual(owner.validate_state_shape(state, self.folder, raw), [])
        # Format choice does not depend on the raised selected capacity.
        self.assertEqual(owner.TASK_ENCODING_CUTOVER_BYTES, 1000000)
        small = {'value':'x'*999982}
        self.assertEqual(len(owner.json_text(small).encode()),1000000)
        self.assertEqual(owner.task_json_text(small),owner.json_text(small))
        small['value'] += 'x'
        self.assertNotEqual(owner.task_json_text(small),owner.json_text(small))

    def test_selected_state_cap_and_unrelated_defaults(self):
        state = self.descendant()
        # Serialization-bound fixture; it is not a valid lifecycle mutation.
        state['current_summary'] += 'x'*(2000000-len(owner.task_json_text(state, self.folder).encode()))
        raw = owner.task_json_text(state,self.folder).encode()
        self.assertEqual(len(raw),2000000)
        (self.folder/'task.json').write_bytes(raw)
        self.assertEqual(owner.read_task_json(self.folder)[0],state)
        self.rejected('ORCH_STATE_LIMIT',owner.task_json_text,state)
        self.rejected('ORCH_STATE_LIMIT',owner.task_json_text,state,self.root/'Tasks/unrelated')
        state['current_summary'] += 'x'
        self.rejected('ORCH_STATE_LIMIT',owner.task_json_text,state,self.folder)
        (self.folder/'task.json').write_bytes(raw+b' ')
        self.rejected('JSON_TOO_LARGE',owner.read_task_json,self.folder)
        self.assertEqual(owner.MAX_JSON_BYTES,1000000)
        self.assertEqual(owner.MAX_PAYLOAD_BYTES,1000000)
        generic=self.root/'generic.json';generic.write_bytes(raw)
        self.rejected('JSON_TOO_LARGE',owner.read_json_file,generic,'generic')
        other=copy.deepcopy(self.state);other['task_id']='TASK-20261002-AAAAAAAA'
        self.rejected('TASK_CAPACITY_ANCESTRY',owner.task_json_text,other,self.folder)

    def test_intent_cap_writer_and_recovery_reader(self):
        intent=self.intent()
        intent['response_content']='x'*(2000000-len(owner.transaction_intent_text(intent,self.folder).encode()))
        raw=owner.transaction_intent_text(intent,self.folder).encode()
        self.assertEqual(len(raw),2000000)
        tmp=self.root/'Tasks/.tmp';tmp.mkdir();path=tmp/('TXN-'+'a'*32+'.json');path.write_bytes(raw)
        self.assertEqual(owner.read_transaction_intent(path,self.root/'Tasks')[0],intent)
        self.rejected('ORCH_INTENT_LIMIT',owner.transaction_intent_text,intent)
        unrelated=copy.deepcopy(intent);unrelated['task_id']='TASK-20261002-AAAAAAAA'
        self.rejected('ORCH_INTENT_LIMIT',owner.transaction_intent_text,unrelated,self.folder)
        path.write_text(json.dumps(unrelated,separators=(',',':'))+'\n')
        self.rejected('JSON_TOO_LARGE',owner.read_transaction_intent,path,self.root/'Tasks')
        intent['response_content']+='x'
        self.rejected('ORCH_INTENT_LIMIT',owner.transaction_intent_text,intent,self.folder)
        path.write_bytes(raw+b' ')
        self.rejected('JSON_TOO_LARGE',owner.read_transaction_intent,path,self.root/'Tasks')
        forged=self.intent();forged['actor']='/other/writer'
        self.rejected('TASK_CAPACITY_INTENT',owner.transaction_intent_text,forged,self.folder)
        forged=self.intent();forged['pre_state_sha256']='0'*64
        self.rejected('TASK_CAPACITY_INTENT',owner.transaction_intent_text,forged,self.folder)
        forged=self.intent();forged['post_state_sha256']='0'*64
        self.rejected('TASK_CAPACITY_INTENT',owner.transaction_intent_text,forged,self.folder)

    def test_actual_historical_admission_shape_does_not_grant_live_capacity(self):
        raw = (EVIDENCE/'historical-repair/original/historical155.json').read_bytes()
        self.assertEqual(sha(raw), '7997dac7dcae92055f9cbdd06d68e58333b81da4ddb4528645eaaf519df926d2')
        self.assertEqual(len(raw), 832557)
        historical = json.loads(raw)
        self.assertEqual(historical['revision'], 155)
        self.assertEqual(owner.validate_state_shape(historical, self.folder, raw.decode()), [])
        self.rejected('TASK_CAPACITY_ANCESTRY', owner.task_json_text, historical, self.folder)
        (self.folder/'task.json').write_bytes(raw)
        self.rejected('TASK_CAPACITY_ANCESTRY', owner.read_task_json, self.folder)
        intent = self.intent(); intent['planned_state'] = historical; intent['expected_revision'] = 154
        self.rejected('TASK_CAPACITY_INTENT', owner.transaction_intent_text, intent, self.folder)
        # The same public validator must retain selected ancestry for larger bytes.
        oversized = raw.decode() + ' ' * (1000001-len(raw))
        self.rejected('TASK_CAPACITY_ANCESTRY', owner.validate_state_shape,
                      historical, self.folder, oversized)
        current_raw = (EVIDENCE/'historical-repair/original/child255.json').read_bytes()
        self.assertEqual(sha(current_raw), '31c3805e387fa4a79f588945ba0e71885e7430370f19cda5379e7c6326ce015a')
        self.assertGreater(len(current_raw), 1000000)
        current = json.loads(current_raw)
        self.assertEqual(owner.validate_state_shape(current, self.folder, current_raw.decode()), [])
        current['orchestration']['writer'] = '/other/writer'
        mismatched = json.dumps(owner.canonical_state(current), ensure_ascii=False, separators=(',', ':'))+'\n'
        self.rejected('TASK_CAPACITY_ANCESTRY', owner.validate_state_shape,
                      current, self.folder, mismatched)
        self.rejected('ORCH_STATE_LIMIT', owner.validate_state_shape,
                      current, self.root/'Tasks/unrelated', mismatched)

    def test_ancestry_and_exact_policy_fail_closed(self):
        changed=copy.deepcopy(self.state);changed['current_summary']+='changed'
        self.rejected('TASK_CAPACITY_PREIMAGE',owner.task_json_text,changed,self.folder)
        for field,value in [('writer','/other/writer'),('generation',2),('execution_id','OTHER')]:
            changed=self.descendant();changed['orchestration'][field]=value
            self.rejected('TASK_CAPACITY_ANCESTRY',owner.task_json_text,changed,self.folder)
        changed=self.descendant();changed['orchestration']=None
        self.rejected('TASK_CAPACITY_ANCESTRY',owner.task_json_text,changed,self.folder)
        changed=self.descendant();changed['orchestration']['events'][0]['actor']='/other/actor'
        self.rejected('TASK_CAPACITY_ANCESTRY',owner.task_json_text,changed,self.folder)
        (self.root/'project.json').write_text('{"project_id":"unrelated"}\n')
        self.rejected('TASK_CAPACITY_IDENTITY',owner.task_json_text,self.state,self.folder)
        (self.root/'project.json').write_bytes((EVIDENCE/'original/project.json').read_bytes())
        # Copy just the reviewed policy into an isolated owner mirror; never alter the staged input.
        mirror=self.root/'mirror/.agents/skills/agent-task';(mirror/'assets').mkdir(parents=True)
        original_file=owner.__file__;self.addCleanup(setattr,owner,'__file__',original_file)
        owner.__file__=str(mirror/'scripts/task_state.py')
        policy=mirror/'assets/task-capacity-exceptions.json'
        self.assertIsNone(owner.capacity_policy(self.folder))
        policy.write_bytes((SKILL/'assets/task-capacity-exceptions.json').read_bytes())
        self.assertEqual(owner.task_json_text(self.state,self.folder).encode(),self.raw)
        policy.write_bytes(policy.read_bytes()+b' ')
        self.rejected('TASK_CAPACITY_POLICY',owner.task_json_text,self.state,self.folder)


if __name__=='__main__':
    unittest.main(verbosity=2)
