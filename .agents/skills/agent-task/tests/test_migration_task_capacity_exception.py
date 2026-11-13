"""Selected migration bounds in disposable fixtures, never canonical Task writes.

Run with AETHER_MIGRATION_CAPACITY_SNAPSHOT pointing to the retained admitted
snapshot and AETHER_CAPACITY_SCRATCH to an existing evidence scratch directory.
The unchanged original capacity tests separately cover the old selected policy.
"""
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('migration_capacity_owner', SKILL / 'scripts/task_state.py')
owner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(owner)
SNAPSHOT = Path(os.environ['AETHER_MIGRATION_CAPACITY_SNAPSHOT']).resolve()
SCRATCH = Path(os.environ['AETHER_CAPACITY_SCRATCH']).resolve()
POLICY = 'task-capacity-TASK-20261010-66C3AADA.json'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


class MigrationCapacityTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=SCRATCH, prefix='migration-capacity-')
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / 'project.json').write_text('{"project_id":"sys4ai-the-aether-flow"}\n')
        self.folder = self.root / 'Tasks' / owner.MIGRATION_CAPACITY_TASK_FOLDER
        self.folder.mkdir(parents=True)
        self.raw = SNAPSHOT.read_bytes()
        self.state = json.loads(self.raw)
        (self.folder / 'task.json').write_bytes(self.raw)
        self.entry = owner.capacity_policy(self.folder)
        self.assertEqual(self.entry['admitted_sha256'], sha(self.raw))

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
                    actor=self.entry['writer'], execution_id=self.entry['execution_id'],
                    generation=self.entry['generation'], expected_revision=self.state['revision'],
                    planned_state=planned, pre_state_sha256=sha(self.raw),
                    post_state_sha256=sha(owner.task_json_text(planned, self.folder).encode()),
                    response_content='')

    def test_admitted_bytes_and_fixed_formatting(self):
        state, raw = owner.read_task_json(self.folder)
        self.assertEqual(raw.encode(), self.raw)
        self.assertEqual(owner.task_json_text(owner.canonical_state(state), self.folder).encode(), self.raw)
        self.assertEqual(owner.validate_state_shape(state, self.folder, raw), [])
        self.assertEqual(owner.TASK_ENCODING_CUTOVER_BYTES, 1000000)
        self.assertEqual(owner.MAX_JSON_BYTES, 1000000)
        self.assertEqual(owner.MAX_PAYLOAD_BYTES, 1000000)
        self.assertEqual(owner.MAX_RESPONSE_BYTES, 250000)
        value = {'value': 'é' * 499991}
        self.assertEqual(len(owner.json_text(value).encode()), 1000000)
        self.assertEqual(owner.task_json_text(value), owner.json_text(value))
        value['value'] += 'x'
        self.assertNotEqual(owner.task_json_text(value), owner.json_text(value))
        self.assertIn('é', owner.task_json_text(value))

    def padded_state(self, source, target):
        # Bounded thread records produce a structurally valid selected Task.
        state = copy.deepcopy(source)
        stamp = state['created_at']
        state['thread_refs'] = []
        def trial(count):
            state['thread_refs'] = [dict(thread_id='isolated-' + str(i), title='x' * 180,
                first_seen_at=stamp, last_seen_at=stamp) for i in range(count)]
            return len(owner.task_json_encoding(owner.canonical_state(state)).encode())
        lo, hi = 0, target // 200
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if trial(mid) <= target: lo = mid
            else: hi = mid - 1
        trial(lo)
        remaining = target - len(owner.task_json_encoding(owner.canonical_state(state)).encode())
        for row in reversed(state['thread_refs']):
            count = min(remaining, 500 - len(row['title']))
            row['title'] += 'z' * count; remaining -= count
            if not remaining: break
        self.assertEqual(remaining, 0)
        return owner.canonical_state(state)

    def test_selected_and_default_state_bounds(self):
        state = self.padded_state(self.descendant(), 24000000)
        raw = owner.task_json_text(state, self.folder).encode()
        self.assertEqual(len(raw), 24000000)
        self.assertEqual(owner.validate_state_shape(state, self.folder, raw.decode()), [])
        (self.folder / 'task.json').write_bytes(raw)
        self.assertEqual(owner.read_task_json(self.folder)[0], state)
        for folder in (None, self.root / 'Tasks/unrelated'):
            self.rejected('ORCH_STATE_LIMIT', owner.task_json_text, state, folder)
        state['current_summary'] += 'x'
        self.rejected('ORCH_STATE_LIMIT', owner.task_json_text, state, self.folder)
        (self.folder / 'task.json').write_bytes(raw + b' ')
        self.rejected('JSON_TOO_LARGE', owner.read_task_json, self.folder)
        generic = self.root / 'generic.json'
        generic.write_bytes(raw)
        self.rejected('JSON_TOO_LARGE', owner.read_json_file, generic, 'generic')
        overhead = len((json.dumps({'value': ''}, separators=(',', ':')) + '\n').encode())
        value = {'value': 'x' * (1000000 - overhead)}
        self.assertEqual(len(owner.task_json_text(value).encode()), 1000000)
        value['value'] += 'x'
        self.rejected('ORCH_STATE_LIMIT', owner.task_json_text, value)

    def test_selected_and_default_intent_bounds_and_reader(self):
        intent = self.intent()
        intent['response_content'] = 'x' * (25000000 - len(owner.transaction_intent_text(intent, self.folder).encode()))
        raw = owner.transaction_intent_text(intent, self.folder).encode()
        self.assertEqual(len(raw), 25000000)
        tmp = self.root / 'Tasks/.tmp'
        tmp.mkdir()
        path = tmp / ('TXN-' + 'a' * 32 + '.json')
        path.write_bytes(raw)
        self.assertEqual(owner.read_transaction_intent(path, self.root / 'Tasks')[0], intent)
        self.rejected('ORCH_INTENT_LIMIT', owner.transaction_intent_text, intent)
        other = copy.deepcopy(intent)
        other['task_id'] = 'TASK-20261010-AAAAAAAA'
        path.write_text(json.dumps(other, separators=(',', ':')) + '\n')
        self.rejected('JSON_TOO_LARGE', owner.read_transaction_intent, path, self.root / 'Tasks')
        small = {'task_id': other['task_id'], 'payload': ''}
        small['payload'] = 'x' * (1000000 - len(owner.transaction_intent_text(small).encode()))
        path.write_text(owner.transaction_intent_text(small))
        self.assertEqual(owner.read_transaction_intent(path, self.root / 'Tasks')[0], small)
        small['payload'] += 'x'
        self.rejected('ORCH_INTENT_LIMIT', owner.transaction_intent_text, small)
        path.write_text(json.dumps(small, separators=(',', ':')) + '\n')
        self.rejected('JSON_TOO_LARGE', owner.read_transaction_intent, path, self.root / 'Tasks')
        intent['response_content'] += 'x'
        self.rejected('ORCH_INTENT_LIMIT', owner.transaction_intent_text, intent, self.folder)
        path.write_bytes(raw + b' ')
        self.rejected('JSON_TOO_LARGE', owner.read_transaction_intent, path, self.root / 'Tasks')
        self.rejected('TRANSACTION_INTENT_SCHEMA', owner.read_transaction_intent, self.root / path.name, self.root / 'Tasks')
        path.unlink()
        path.symlink_to(self.folder / 'task.json')
        self.rejected('UNSAFE_SYMLINK', owner.read_transaction_intent, path, self.root / 'Tasks')

    def test_identity_history_preimage_and_intent_rejection(self):
        changed = copy.deepcopy(self.state)
        changed['current_summary'] += 'changed'
        self.rejected('TASK_CAPACITY_PREIMAGE', owner.task_json_text, changed, self.folder)
        for field, value in [('writer', '/other/writer'), ('generation', 6), ('execution_id', 'OTHER'), ('manager_id', 'OTHER')]:
            changed = self.descendant()
            changed['orchestration'][field] = value
            self.rejected('TASK_CAPACITY_ANCESTRY', owner.task_json_text, changed, self.folder)
        for field, value in [('task_id', 'TASK-20261010-AAAAAAAA'), ('name', 'Changed'), ('revision', self.state['revision'] - 1)]:
            changed = self.descendant()
            changed[field] = value
            self.rejected('TASK_CAPACITY_ANCESTRY', owner.task_json_text, changed, self.folder)
        for field in ('events', 'history'):
            changed = self.descendant()
            changed['orchestration'][field] = ([{'fixture': 'changed-history'}] if field == 'history' else [])
            self.rejected('TASK_CAPACITY_ANCESTRY', owner.task_json_text, changed, self.folder)
        for field, value in [('actor', '/other/writer'), ('generation', 6), ('execution_id', 'OTHER'),
                             ('pre_state_sha256', '0' * 64), ('post_state_sha256', '0' * 64),
                             ('expected_revision', self.state['revision'] - 1)]:
            forged = self.intent()
            forged[field] = value
            self.rejected('TASK_CAPACITY_INTENT', owner.transaction_intent_text, forged, self.folder)
        (self.root / 'project.json').write_text('{"project_id":"other"}\n')
        self.rejected('TASK_CAPACITY_IDENTITY', owner.read_task_json, self.folder)

    def mirror(self):
        mirror = self.root / 'mirror/.agents/skills/agent-task'
        (mirror / 'assets').mkdir(parents=True)
        original = owner.__file__
        self.addCleanup(setattr, owner, '__file__', original)
        owner.__file__ = str(mirror / 'scripts/task_state.py')
        return mirror / 'assets' / POLICY

    def test_missing_tampered_policy_and_canonical_path(self):
        path = self.mirror()
        self.assertIsNone(owner.capacity_policy(self.folder))
        self.assertEqual(owner.state_capacity(self.state, self.folder), 1000000)
        path.write_bytes((SKILL / 'assets' / POLICY).read_bytes())
        self.assertEqual(owner.read_task_json(self.folder)[1].encode(), self.raw)
        self.assertIsNone(owner.capacity_policy(self.root / 'elsewhere' / self.folder.name))
        path.write_bytes(path.read_bytes() + b' ')
        self.rejected('TASK_CAPACITY_POLICY', owner.read_task_json, self.folder)
        path.unlink()
        path.symlink_to(self.root / 'missing')
        self.rejected('UNSAFE_SYMLINK', owner.read_task_json, self.folder)

    def test_pretty_admission_and_historical_shape_are_separate(self):
        # A deliberately minimal serialization-only fixture proves the formerly
        # hardcoded compact admission check. It is not a native Task record.
        state = copy.deepcopy(self.state)
        state['orchestration'] = {key: self.state['orchestration'][key]
                                  for key in ('writer', 'execution_id', 'generation', 'manager_id')}
        state['orchestration'].update(events=[], history=[])
        raw = owner.json_text(owner.canonical_state(state)).encode()
        self.assertLess(len(raw), 1000000)
        entry = copy.deepcopy(self.entry)
        entry.update(admitted_sha256=sha(raw), events_count=0,
                     events_sha256=owner.capacity_digest([]), history_sha256=owner.capacity_digest([]))
        policy = self.mirror()
        policy.write_text(json.dumps({'version': 1, 'exceptions': [entry]}, indent=2) + '\n')
        pin = owner.MIGRATION_CAPACITY_POLICY_SHA256
        self.addCleanup(setattr, owner, 'MIGRATION_CAPACITY_POLICY_SHA256', pin)
        owner.MIGRATION_CAPACITY_POLICY_SHA256 = sha(policy.read_bytes())
        self.assertEqual(owner.task_json_text(owner.canonical_state(state), self.folder).encode(), raw)
        changed = copy.deepcopy(state)
        changed['current_summary'] += 'changed'
        self.rejected('TASK_CAPACITY_PREIMAGE', owner.task_json_text, changed, self.folder)
        # Actual retained snapshot still has pure historical shape semantics
        # inside the default cap even though this isolated policy selects another
        # preimage. No live read or writer acquires capacity from that check.
        self.assertLessEqual(len(self.raw), 1000000)
        self.assertEqual(owner.validate_state_shape(self.state, self.folder, self.raw.decode()), [])
        self.rejected('TASK_CAPACITY_PREIMAGE', owner.read_task_json, self.folder)


if __name__ == '__main__':
    unittest.main(verbosity=2)
