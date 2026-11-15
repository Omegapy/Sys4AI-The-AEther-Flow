"""Regressions for the historical read path with a physically moved fixture."""

from copy import deepcopy
import hashlib
import json
from pathlib import Path
import stat
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools/physics'))
import formal_check
import run_confined
import source_records
from retained_evidence import PRE_CLEANUP_RUNNER
from source_records import RecordError


class RelocatedFormal(unittest.TestCase):
    def setUp(self):
        temporary = Path(self.enterContext(tempfile.TemporaryDirectory())).resolve()
        self.recorded = temporary / 'original' / 'project'
        self.checkout = temporary / 'alternate "review": copy' / 'deeper' / 'repo'
        self.profile_ref = {'path': 'native-profile.json', 'sha256': '1' * 64}
        self.profile = {
            'tools': {tool: {'path': 'runtime/bin/' + tool}
                      for tool in ('lean', 'lake', 'leanchecker', 'typst')},
            'selection': self.save(self.recorded, 'runtime-selection.json', json.dumps({
                'lean': {'root': 'runtime/lean'}, 'typst': {'font_root': 'runtime/fonts'},
            })),
            'lean_paths': ['runtime/lean/lib/lean'],
            'system_reads': run_confined.NATIVE_SYSTEM_READS,
        }
        self.source = self.save(self.recorded, 'owner/work/Probe.lean', 'def probe := 1\n')
        self.olean = self.save(self.recorded, 'owner/lib/Probe.olean', 'frozen object bytes')
        self.inputs = [
            self.source, self.olean,
            self.save(self.recorded, 'owner/work/lakefile.toml', 'name = "Probe"\nversion = "1.0.0"\n'),
            self.save(self.recorded, 'owner/work/lake-manifest.json', json.dumps({
                'version': '1.2.0', 'name': 'Probe', 'lakeDir': '.lake',
                'packagesDir': '.lake/packages', 'packages': [],
            })),
        ]
        self.rows = {tool: self.observation(self.recorded, tool) for tool in self.profile['tools']}
        self.checkout.parent.mkdir(parents=True)
        self.recorded.rename(self.checkout)
        self.scope = self.checkout / 'owner'
        self.enterContext(patch.object(source_records, 'ROOT', self.checkout))
        self.enterContext(patch.object(run_confined, 'ROOT', self.checkout))
        self.enterContext(patch.object(formal_check, 'ROOT', self.checkout))
        self.enterContext(patch.object(formal_check, '_RETAINED_ROOT', self.recorded))
        self.enterContext(patch.object(run_confined, '_validate_profile', return_value=self.profile))

    @staticmethod
    def save(root, relative, text):
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        data = text.encode()
        path.write_bytes(data)
        return {'path': relative, 'sha256': hashlib.sha256(data).hexdigest()}

    def observation(self, root, tool):
        source = str(root / self.source['path'])
        staging = 'owner/stage'
        cwd = 'owner/work'
        arguments = {
            'lean': ['--run', source, 'Probe', str(root / staging / 'out'),
                     ':'.join(str(root / path) for path in ('owner/lib', 'runtime/lean/lib/lean'))],
            'lake': ['env', 'lean', source],
            'leanchecker': ['--fresh', 'Probe'],
            'typst': ['compile', source, str(root / staging / 'out.pdf')],
        }[tool]
        module_paths = ['owner/lib']
        with patch.object(source_records, 'ROOT', root), patch.object(run_confined, 'ROOT', root):
            command, environment, policy = run_confined.native_context(
                self.profile, tool, arguments, [source_records.reference(ref) for ref in self.inputs],
                root / staging, [root / path for path in module_paths], root / cwd,
            )
        return dict.fromkeys(run_confined.NATIVE_RUN_KEYS.split()) | {
            'schema_version': 1, 'kind': 'native_run', 'profile': self.profile_ref, 'tool': tool,
            'argv': command[3:], 'requested_arguments': arguments, 'module_paths': module_paths,
            'environment': environment, 'policy': policy, 'policy_sha256': hashlib.sha256(policy.encode()).hexdigest(),
            'inputs': self.inputs, 'staging': staging, 'cwd': cwd,
            'limits': ('Seatbelt file/network/exec and inherited fork rules; per-file RLIMIT_FSIZE; '
                       'sampled aggregate RSS/process/output bounds, no aggregate kernel quota.'),
        }

    def observe(self, row, **options):
        return formal_check._retained_observation(row, self.profile_ref, PRE_CLEANUP_RUNNER, **options)

    def test_relocated_context_matches_all_tools_without_mutating_the_rows(self):
        frozen = deepcopy(self.rows)
        with patch('subprocess.Popen', side_effect=AssertionError('historical reader launched a process')):
            for tool, row in self.rows.items():
                with self.subTest(tool=tool):
                    self.assertIs(self.observe(row, scope=self.scope), self.profile)
        self.assertFalse(self.recorded.exists())
        self.assertEqual(self.rows, frozen)

    def test_changed_native_context_fails_even_with_a_rehashed_policy(self):
        original = self.rows['lean']
        for field in ('argv', 'environment', 'policy', 'policy_sha256'):
            row = deepcopy(original)
            if field == 'argv':
                row['argv'][-1] = str(self.checkout / 'owner/lib')
            elif field == 'environment':
                row['environment']['LEAN_PATH'] += ':/different'
            elif field == 'policy':
                row['policy'] += '(allow file-read-metadata (literal "/different"))'
                row['policy_sha256'] = hashlib.sha256(row['policy'].encode()).hexdigest()
            else:
                row['policy_sha256'] = '0' * 64
            with self.subTest(field=field), self.assertRaisesRegex(RecordError, '^native_observation_context_changed$'):
                self.observe(row)

    def test_relocation_still_checks_local_bytes_read_grants_and_owner_scope(self):
        row = self.rows['lake']
        with self.assertRaisesRegex(RecordError, '^reference_read_scope$'):
            self.observe(row, reads=['owner/lib'])
        with self.assertRaisesRegex(RecordError, '^native_observation_owner_scope$'):
            self.observe(row, scope=self.scope / 'work')
        (self.checkout / self.source['path']).write_text('def probe := 2\n')
        with self.assertRaisesRegex(RecordError, '^changed_reference:owner/work/Probe.lean$'):
            self.observe(row, scope=self.scope)

    def test_live_context_keeps_checkout_paths_and_the_cleanup_deadline(self):
        live_row = self.observation(self.checkout, 'lean')
        with patch.object(run_confined, 'native_ref', return_value=PRE_CLEANUP_RUNNER), patch.object(
                formal_check, '_retained_observation', side_effect=AssertionError('live reader used archive coordinates')):
            self.assertIs(formal_check._observation_context(live_row, self.profile_ref), self.profile)
            with self.assertRaisesRegex(RecordError, '^native_observation_context_changed$'):
                formal_check._observation_context(self.rows['lean'], self.profile_ref)
        self.assertEqual(run_confined.NATIVE_CLEANUP_SECONDS, 60)

    def test_checkout_object_modes_keep_exact_bytes_and_live_readonly_checks(self):
        root = 'owner/view/objects'
        copied = self.save(self.checkout, root + '/Probe.olean', 'frozen object bytes')
        compilation = self.save(self.checkout, 'owner/compilation.json', '{}')
        view = {
            'owner': {}, 'root': root, 'compilations': [compilation],
            'entries': [{'module': 'Probe', 'source': self.olean, 'copy': copied}],
        }
        view_ref = self.save(self.checkout, 'owner/view/object-view.json', json.dumps(view))
        compiled = {'phase': 'compile', 'profile': self.profile_ref, 'objects': [self.olean],
                    'request': {'module': 'Probe', 'object_root': 'owner/lib'}}
        directory, member = self.checkout / root, self.checkout / copied['path']
        directory.chmod(0o755)
        member.chmod(0o644)
        self.enterContext(patch.object(formal_check, '_leaf', return_value=view))
        self.enterContext(patch.object(formal_check, '_owned', return_value=({}, self.scope)))
        self.enterContext(patch.object(formal_check, '_profile', return_value=self.profile))

        def read(*, retained=False):
            return formal_check._object_view(view_ref, [compilation], [compiled], self.profile_ref, {},
                                            self.scope / 'stage', retained=retained)

        self.assertEqual(read(retained=True)[1], [copied])
        self.assertEqual((stat.S_IMODE(directory.stat().st_mode), stat.S_IMODE(member.stat().st_mode)), (0o755, 0o644))
        with self.assertRaisesRegex(RecordError, '^formal_view_not_readonly$'):
            read()
        with patch.object(formal_check, '_RETAINED_ROOT', self.checkout):
            with self.assertRaisesRegex(RecordError, '^formal_view_not_readonly$'):
                read(retained=True)
        for path, mode in ((directory, 0o775), (member, 0o646)):
            previous = stat.S_IMODE(path.stat().st_mode)
            path.chmod(mode)
            try:
                with self.assertRaisesRegex(RecordError, '^formal_view_not_readonly$'):
                    read(retained=True)
            finally:
                path.chmod(previous)
        member.write_text('different object bytes')
        with self.assertRaisesRegex(RecordError, '^changed_reference:owner/view/objects/Probe.olean$'):
            read(retained=True)
