"""Schema 2 commit-stage configuration: validates identity and settings, grants nothing."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
sys.path.insert(0, str(SCRIPTS))
import curator_policy as policy

STAGE = {
    'schema_version': 2, 'module_id': 'project-curator', 'module_version': '2.0.0',
    'project': {'id': 'p', 'repository_id': None, 'coordination_root': '/selected'},
    'trigger': 'project-commit',
    'documentation_stage': {'enabled': True, 'role': 'documentation-curator',
                            'twin_scope': 'human-html.json', 'density_budgets': 'agent-markdown-budgets.json'},
}


class StageConfig(unittest.TestCase):
    def test_valid_config_reports_commit_stage_and_allows_nothing(self):
        result = policy.inspect_policy(copy.deepcopy(STAGE))
        self.assertEqual((result['state'], result['code'], result['allowed'], result['missing']),
                         ('commit_stage', 'commit_workflow_only', False, []))
        self.assertEqual(policy.evaluate_operation(copy.deepcopy(STAGE), None, {}, {}),
                         policy.decision('blocked', 'commit_stage_only'))

    def test_unattended_fields_and_other_triggers_are_rejected(self):
        cases = [('schedule', {'enabled': False}), ('hook_installed', False), ('service_installed', False),
                 ('entitlements', []), ('trigger', 'session-start'), ('module_version', '1.0.0')]
        for key, value in cases:
            selected = copy.deepcopy(STAGE); selected[key] = value
            with self.assertRaises(policy.PolicyError, msg=key):
                policy.validate_policy(selected)

    def test_stage_settings_are_bounded(self):
        for key, value in [('enabled', 'yes'), ('role', 'curator-manager'), ('twin_scope', '/abs/scope.json'),
                           ('twin_scope', '../scope.json'), ('density_budgets', 'budgets.yaml'), ('extra', 1)]:
            selected = copy.deepcopy(STAGE); selected['documentation_stage'][key] = value
            with self.assertRaises(policy.PolicyError, msg=key):
                policy.validate_policy(selected)
        selected = copy.deepcopy(STAGE); selected['project']['coordination_root'] = 'relative'
        with self.assertRaises(policy.PolicyError):
            policy.validate_policy(selected)

    def test_cli_validate_is_read_only(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td); source = root / 'curator.yaml'
            source.write_text(json.dumps(STAGE)); before = source.read_bytes()
            result = subprocess.run([sys.executable, '-B', str(SCRIPTS / 'curator.py'), 'validate', '--policy', str(source)],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            out = json.loads(result.stdout)
            self.assertEqual((out['state'], out['allowed'], out['valid']), ('commit_stage', False, True))
            self.assertEqual(list(root.iterdir()), [source]); self.assertEqual(source.read_bytes(), before)

    def test_project_config_validates(self):
        project = Path(__file__).resolve().parents[4] / 'curator.yaml'
        if not project.exists():
            self.skipTest('no project curator.yaml beside this skill')
        self.assertEqual(policy.inspect_policy(policy.load_policy(project))['state'], 'commit_stage')


if __name__ == '__main__':
    unittest.main()
