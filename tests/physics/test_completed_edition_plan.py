"""Check retained plan and role evidence for completed edition reads."""

import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[2]
OWNER = ROOT / '.agents/skills/agent-task/scripts/orchestration_state.py'
SPEC = importlib.util.spec_from_file_location('completed_edition_plan_owner', OWNER)
ORCH = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ORCH)


class CompletedEditionPlan(unittest.TestCase):
    def test_completed_result_uses_the_exact_archived_plan(self):
        task = {'task_id': ORCH._EDITION_TASK, 'status': 'completed'}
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
                        ORCH._EDITION_PLAN, {'task_id': ORCH._EDITION_TASK, 'status': status},
                        {'stage': stage}, purpose,
                    ),
                    ORCH._EDITION_PLAN,
                )

    def test_completed_read_checks_the_original_role_after_live_role_edits(self):
        task = {'task_id': ORCH._EDITION_TASK, 'status': 'completed',
                'orchestration': {'stage': 'finished'}}
        retained = Path(ORCH._publication_evidence.retained_reader(task, task['orchestration'], 'result'))
        catalog = (ROOT / retained.parent.parent / 'family-local-publisher-catalog-r3435.json').read_bytes()
        saved = next(row for row in json.loads(catalog)['valid_roles']
                     if row['name'] == 'physics-delivery-engineer')
        selection = {
            'name': saved['name'], 'role_path': saved['role_file'], 'agents_path': saved['agents_file'],
            'role_sha256': saved['role_sha256'], 'agents_sha256': saved['agents_sha256'],
            'catalog': {'path': 'admitted-catalog.json', 'sha256': hashlib.sha256(catalog).hexdigest()},
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            shutil.copytree(ROOT / retained / 'Roles', root / retained / 'Roles')
            shutil.copytree(ROOT / retained / 'Roles', root / 'Roles')
            for path in ('SOUL.md', '.agents/skills/communication-physics-writing/references/lean-typst-publication.md'):
                destination = root / retained / path
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / retained / path, destination)
            helper = Path('.agents/skills/manage-subagent-roles/scripts/role_catalog.py')
            (root / helper).parent.mkdir(parents=True)
            shutil.copy2(ROOT / helper, root / helper)
            (root / 'admitted-catalog.json').write_bytes(catalog)
            live_role = root / selection['role_path']
            live_role.write_bytes(live_role.read_bytes() + b'\nReport the exact edition.\n')

            ORCH.edition_role(selection, root, task, 'result')
            with self.assertRaisesRegex(ORCH.OrchestrationError, 'Role changed'):
                ORCH.edition_role(selection, root, task, 'write')

            archived_role = root / retained / selection['role_path']
            archived_role.write_bytes(live_role.read_bytes())
            with self.assertRaisesRegex(ORCH.OrchestrationError, 'Role changed'):
                ORCH.edition_role(selection, root, task, 'result')

    def test_saved_admission_selects_archived_plan_only_inside_completed_read(self):
        provider = ORCH._publication_evidence
        assignment = {key: None for key in ('native_id', 'native_receipt', 'role_reads',
                                           'baseline', 'round', 'role', 'fit', 'context', 'generation')}
        assignment['assignment_id'] = 'publisher'
        saved_state = {'stage': 'active', 'events': [{'revision': 1}],
                       'manager_id': 'manager', 'assignments': {'publisher': assignment, 'manager': assignment}}
        saved = {'task_id': ORCH._EDITION_TASK, 'status': 'open', 'revision': 1,
                 'orchestration': saved_state}
        completed_state = {**saved_state, 'stage': 'finished', 'events': [{'revision': 1}, {'revision': 2}]}
        completed = {**saved, 'status': 'completed', 'revision': 2, 'orchestration': completed_state}
        root, folder = ROOT, ROOT / 'Tasks' / ORCH._EDITION_TASK_FOLDER
        plan = ORCH._EDITION_PLAN

        def selected_plan(admission):
            return provider.work_scope_plan(plan, admission, admission['orchestration'], assignment,
                                            root, folder, 'write', require=ORCH._edition_require)

        self.assertEqual(selected_plan(saved), plan)
        with provider.read_admissions(completed, root, folder, selected=True):
            self.assertEqual(selected_plan(saved), provider.approved_plan_ref(plan, completed, completed_state, 'result'))
            detached = {**saved, 'orchestration': {**saved_state, 'events': [{'revision': 0}]}}
            with self.assertRaisesRegex(ORCH.OrchestrationError, 'detached'):
                selected_plan(detached)
        self.assertEqual(selected_plan(saved), plan)

    def test_completed_read_checks_archived_workflow_bytes(self):
        provider = ORCH._publication_evidence
        task = {'task_id': ORCH._EDITION_TASK, 'status': 'completed',
                'orchestration': {'stage': 'finished'}}
        archive = Path(provider.retained_reader(task, task['orchestration'], 'result'))
        path = Path('docs/physics-workflow.md')
        original = (ROOT / archive / path).read_bytes()
        ref = {'path': str(path), 'sha256': hashlib.sha256(original).hexdigest()}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            live = root / path
            live.parent.mkdir(parents=True)
            live.write_bytes(original + b'\nUpdated writing guidance.\n')
            retained = root / archive / path
            retained.parent.mkdir(parents=True)
            retained.write_bytes(original)
            with self.assertRaisesRegex(ORCH.OrchestrationError, 'bytes changed'):
                ORCH.evidence(ref, root)
            with provider.read_admissions(task, root, root / 'Tasks', selected=True):
                ORCH.evidence(ref, root)
                retained.write_bytes(live.read_bytes())
                with self.assertRaisesRegex(ORCH.OrchestrationError, 'bytes changed'):
                    ORCH.evidence(ref, root)

    def test_completed_read_reuses_only_the_exact_task_traversal(self):
        state = {'stage': 'finished', 'subtasks': {}}
        task = {'task_id': ORCH._EDITION_TASK, 'status': 'completed', 'orchestration': state,
                'description': 'Verify the release', 'definition_of_done': ['Inspect evidence']}
        source = b'checked dependency'
        subtask = {'task_digest': ORCH.task_digest(task), 'baseline': {'dependencies': [], 'inputs': [
            {'path': 'dependency.txt', 'sha256': hashlib.sha256(source).hexdigest()}]}}
        state['subtasks']['CHECK'] = subtask
        provider = ORCH._publication_evidence

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            folder = root / 'Tasks' / ORCH._EDITION_TASK_FOLDER
            path = root / 'dependency.txt'
            path.write_bytes(source)
            with patch.object(ORCH, 'evidence_list', wraps=ORCH.evidence_list) as evidence:
                with provider.read_admissions(task, root, folder, selected=True):
                    ORCH.current_subtask(state, 'CHECK', task, root, folder)
                    with provider.read_admissions(task, root, folder, selected=True):
                        ORCH.current_subtask(state, 'CHECK', task, root, folder)
                    self.assertEqual(evidence.call_count, 1)
                    ORCH.current_subtask(state, 'CHECK', dict(task), root, folder)
                    self.assertEqual(evidence.call_count, 2)
                path.write_bytes(b'changed dependency')
                with self.assertRaisesRegex(ORCH.OrchestrationError, 'bytes changed'):
                    ORCH.current_subtask(state, 'CHECK', task, root, folder)
