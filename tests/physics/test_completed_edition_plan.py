"""Check the approved plan anchor used by completed edition reads."""

import importlib.util
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
OWNER = ROOT / '.agents/skills/agent-task/scripts/orchestration_state.py'
SPEC = importlib.util.spec_from_file_location('completed_edition_plan_owner', OWNER)
ORCH = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ORCH)


class CompletedEditionPlan(unittest.TestCase):
    def test_completed_result_uses_the_exact_archived_plan(self):
        task = {'status': 'completed'}
        execution = {'stage': 'finished'}
        ref = ORCH._publication_evidence.approved_plan_ref(ORCH._EDITION_PLAN, task, execution, 'result')
        approved = (ROOT / ref['path']).read_bytes()

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            live = root / ORCH._EDITION_PLAN['path']
            live.parent.mkdir(parents=True)
            live.write_bytes(b' ' * (ORCH._EDITION_METADATA_BYTES + 1))
            archive = root / ref['path']
            archive.parent.mkdir(parents=True)
            archive.write_bytes(approved)
            self.assertEqual(ORCH._edition_json(root, ref)['revision'], 2)

            archive.write_bytes(approved + b' ')
            with self.assertRaisesRegex(ORCH.OrchestrationError, 'bytes changed'):
                ORCH._edition_json(root, ref)

    def test_other_operations_keep_the_live_plan_binding(self):
        for status, stage, purpose in (
            ('open', 'active', 'result'),
            ('open', 'finished', 'result'),
            ('completed', 'finished', 'write'),
            ('completed', 'finished', 'observation'),
        ):
            with self.subTest(status=status, stage=stage, purpose=purpose):
                self.assertEqual(
                    ORCH._publication_evidence.approved_plan_ref(
                        ORCH._EDITION_PLAN, {'status': status}, {'stage': stage}, purpose,
                    ),
                    ORCH._EDITION_PLAN,
                )
