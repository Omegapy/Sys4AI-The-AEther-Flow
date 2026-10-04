"""Explicit configuration authority and recovery; no backend installation."""
from datetime import datetime,timedelta,timezone
from pathlib import Path
import tempfile
import copy
import shutil
import sys
import unittest
from support import PACKAGE,make_project,bind_director,write_json
from ontology_core import read_json,sha256,OntologyError
from ontology_profiles import configure_profile,preview_profile,health


class ProfileConfiguration(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix='ontology-profile-setup-');self.root=make_project(Path(self.tmp.name)/'project');bind_director(self.root)
        write_json(self.root/'ontology-advanced.yaml',{'schema_version':1,'profiles':{'standards':{'enabled':False},'guards':{'enabled':False}},'extensions':[],'limits':{}})
    def tearDown(self):self.tmp.cleanup()
    def authority(self,profile,enabled,expected):
        now=datetime.now(timezone.utc)
        return {'schema_version':1,'operation_id':'ONTPROFILE-test-0001','operation':'configure-profile','project_id':'example','profile':profile,'enabled':enabled,'expected_config_sha256':expected,'actor_id':'/root','actor_kind':'director','native_receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root','agent_status':'running'}]}},'observed_at':now.isoformat(),'expires_at':(now+timedelta(minutes=2)).isoformat()}
    def test_selected_enable_and_replay(self):
        expected=sha256(self.root/'ontology-advanced.yaml');grant=self.authority('standards',True,expected)
        result=configure_profile(self.root,'standards',True,expected,grant)
        self.assertEqual(result['status'],'configured');self.assertFalse(result['provisioned']);self.assertFalse((self.root/'.venv-ontology-standards').exists())
        cfg=read_json(self.root/'ontology-advanced.yaml');self.assertFalse(cfg['profiles']['guards']['enabled']);self.assertTrue(cfg['profiles']['standards']['enabled'])
        self.assertTrue(configure_profile(self.root,'standards',True,expected,grant)['replayed'])
        self.assertEqual(health(self.root)['status'],'backend_unavailable')
    def test_wrong_or_expired_authority_preserves_config(self):
        expected=sha256(self.root/'ontology-advanced.yaml');grant=self.authority('standards',True,expected);grant['actor_id']='/ordinary-child'
        with self.assertRaises(OntologyError):configure_profile(self.root,'standards',True,expected,grant)
        self.assertEqual(sha256(self.root/'ontology-advanced.yaml'),expected)
    def test_incomplete_enabled_guard_fails_closed(self):
        cfg=read_json(self.root/'ontology-advanced.yaml');cfg['profiles']['guards']['enabled']=True;write_json(self.root/'ontology-advanced.yaml',cfg)
        expected=sha256(self.root/'ontology-advanced.yaml');grant=self.authority('standards',True,expected)
        with self.assertRaises(OntologyError) as error:configure_profile(self.root,'standards',True,expected,grant)
        self.assertEqual(error.exception.code,'guard_schema');self.assertEqual(sha256(self.root/'ontology-advanced.yaml'),expected)
    def test_partial_receipt_recovery(self):
        expected=sha256(self.root/'ontology-advanced.yaml');grant=self.authority('standards',True,expected)
        result=configure_profile(self.root,'standards',True,expected,grant)
        (self.root/result['receipt_path']).unlink()
        recovered=configure_profile(self.root,'standards',True,expected,grant)
        self.assertEqual(recovered['status'],'configured');self.assertTrue((self.root/recovered['receipt_path']).exists())


def confirmed_manager(test, writes=None):
    """Real Task owner checks with conspicuously synthetic native fixtures."""
    sys.path.insert(0, str(PACKAGE.parent / 'agent-task/tests'))
    from test_orchestration_state import OrchestrationTests
    driver = OrchestrationTests(methodName='test_legacy_and_v2_read_only_and_strict_keys')
    original = driver.manager_data
    def manager_data(aid):
        data = original(aid)
        data['fit']['writes'] = writes if writes is not None else ['ontology-advanced.yaml', 'control_records/ontology']
        return data
    driver.manager_data = manager_data
    driver.setUp()
    test.addCleanup(driver.tearDown)
    shutil.copytree(PACKAGE.parent / 'agent-task', driver.root / '.agents/skills/agent-task',
                    dirs_exist_ok=True, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
    return driver


def manager_authority(driver, authority):
    relative = (driver.folder.relative_to(driver.root) / 'task.json').as_posix()
    return dict(authority, actor_kind='manager', actor_id=driver.actor,
                native_receipt=driver.roster(driver.actor, 'running'),
                task={'path': relative, 'sha256': sha256(driver.root / relative),
                      'task_id': driver.state['task_id'], 'execution_id': driver.exec_id,
                      'generation': driver.generation, 'assignment_id': 'manager1'})


class ManagerProfileConfiguration(unittest.TestCase):
    def setUp(self):
        self.driver = confirmed_manager(self)
        self.root = make_project(self.driver.root)
        bind_director(self.root)
        write_json(self.root / 'ontology-advanced.yaml', {'schema_version': 1,
                   'profiles': {'standards': {'enabled': False}, 'guards': {'enabled': False}},
                   'extensions': [], 'limits': {}})
        self.expected = sha256(self.root / 'ontology-advanced.yaml')
        self.director = ProfileConfiguration.authority(self, 'standards', True, self.expected)
        self.authority = manager_authority(self.driver, self.director)

    def test_current_manager_enable_replay_and_partial_receipt_recovery(self):
        task = self.root / self.authority['task']['path']
        before_task = task.read_bytes()
        result = configure_profile(self.root, 'standards', True, self.expected, self.authority)
        self.assertEqual(result['status'], 'configured')
        self.assertEqual(result['authority'], self.authority)
        self.assertFalse(result['provisioned'])
        self.assertFalse((self.root / '.venv-ontology-standards').exists())
        cfg = read_json(self.root / 'ontology-advanced.yaml')
        self.assertTrue(cfg['profiles']['standards']['enabled'])
        self.assertFalse(cfg['profiles']['guards']['enabled'])
        self.assertTrue(configure_profile(self.root, 'standards', True, self.expected, self.authority)['replayed'])
        (self.root / result['receipt_path']).unlink()
        self.assertEqual(configure_profile(self.root, 'standards', True, self.expected, self.authority)['status'], 'configured')
        self.assertEqual(task.read_bytes(), before_task)

    def test_invalid_manager_bindings_and_director_overlap_preserve_config(self):
        cases = []
        for key, value, code in [('generation', 2, 'manager_unconfirmed'),
                                 ('sha256', '0' * 64, 'task_changed'),
                                 ('task_id', 'TASK-other', 'manager_unconfirmed'),
                                 ('execution_id', 'other-execution', 'manager_unconfirmed'),
                                 ('assignment_id', 'other-manager', 'manager_unconfirmed')]:
            grant = copy.deepcopy(self.authority)
            grant['task'][key] = value
            cases.append((key, grant, code))
        grant = copy.deepcopy(self.authority)
        grant.update(actor_id='/root/wrong', native_receipt=self.driver.roster('/root/wrong', 'running'))
        cases.append(('actor', grant, 'manager_unconfirmed'))
        grant = copy.deepcopy(self.authority)
        grant['native_receipt']['result']['agents'] = []
        cases.append(('native observation', grant, 'publisher_not_running'))
        grant = copy.deepcopy(self.authority)
        grant['expires_at'] = '2000-01-01T00:00:00Z'
        cases.append(('expired', grant, 'grant_expired'))
        grant = copy.deepcopy(self.authority)
        grant['project_id'] = 'other-project'
        cases.append(('project', grant, 'grant_project'))
        cases.append(('Director overlap', self.director, 'manager_owns_scope'))
        for label, grant, code in cases:
            with self.subTest(label=label):
                with self.assertRaises(OntologyError) as error:
                    configure_profile(self.root, 'standards', True, self.expected, grant)
                self.assertEqual(error.exception.code, code)
                self.assertEqual(sha256(self.root / 'ontology-advanced.yaml'), self.expected)
                self.assertFalse((self.root / 'control_records/ontology/profile-setup').exists())

    def test_manager_without_configuration_scope_is_rejected(self):
        driver = confirmed_manager(self, writes=['control_records/ontology'])
        root = make_project(driver.root)
        expected = sha256(root / 'ontology-advanced.yaml')
        authority = manager_authority(driver, ProfileConfiguration.authority(self, 'standards', True, expected))
        with self.assertRaises(OntologyError) as error:
            configure_profile(root, 'standards', True, expected, authority)
        self.assertEqual(error.exception.code, 'manager_scope')
        self.assertEqual(sha256(root / 'ontology-advanced.yaml'), expected)

    def test_protected_native_task_cannot_use_schema_one_profile_grant(self):
        from unittest.mock import patch
        with patch('ontology_authority.validate_manager_binding'), patch('ontology_authority.read_task',
                  return_value=({'orchestration': {'version': 2}}, None)):
            with self.assertRaises(OntologyError) as error:
                configure_profile(self.root, 'standards', True, self.expected, self.authority)
        self.assertEqual(error.exception.code, 'grant_version')
        self.assertEqual(sha256(self.root / 'ontology-advanced.yaml'), self.expected)


if __name__=='__main__':unittest.main()

