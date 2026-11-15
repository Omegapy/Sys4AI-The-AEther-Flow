"""Synthetic complete-module reader tests, not native or scientific qualification.

Execution/owner/environment descriptors are injected explicitly. The real raw
parser, structural comparisons, statement and public record readers run intact.
No recorded native run is relabeled and no installed source is changed.
"""
from contextlib import ExitStack, contextmanager
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools/physics'))
import formal_check as formal
import run_confined
from source_records import ROOT, RecordError, load_json, reference, sha

WORK = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE'


class Fixture:
    def __init__(self, folder):
        self.folder = folder
        self.calls = []
        self.hook = None
        self.names = ['Synthetic.first', 'Synthetic.second']
        self.rows = [dict(name=n, name_structure=formal._name_from_key(n), kind='theorem',
                          universes=[], universe_names=[], type=['sort', ['zero']], body=['nat', 1],
                          origin='Synthetic', unsafe=False, partial=False,
                          extra={'all': [n]}, dependencies=[]) for n in self.names]
        self.header = dict(kind='lean_structural_export', version=1, module='Synthetic', selected=self.names,
                           initializers=False, extensions=False, plugins=[], trustLevel=0,
                           modules=['Synthetic'], owned_declarations=self.names, missing=[],
                           scope='complete-module', name_encoding='lean-name-key-v1')
        self.profile = self.save('profile', {'limits': {'staging_output_bytes': 128 << 20}})
        self.qual = self.save('qualification', {'synthetic': True})
        self.exporter = self.save('exporter', {'synthetic': 'exporter'})
        self.rechecker = self.save('rechecker', {'synthetic': 'rechecker'})
        self.source = self.save('source', {'synthetic': 'source'})
        self.object = self.save('object', {'synthetic': 'object'})
        inventory = self.save('inventory-roots', {'roots': [{'root': 'synthetic-runtime'}]})
        self.toolchain = self.save('toolchain', {'prepared_file_inventory': inventory})
        self.serializer = self.save('serializer', {'synthetic': True})
        self.owner = {'binding': {'actor': 'synthetic-checker'}, 'admission': self.qual, 'baseline': '0' * 64}
        common = dict(profile=self.profile, qualification=self.qual, sources=[self.source],
                      objects=[self.object], imports=[], owner=self.owner, code=self.exporter,
                      request={'module': 'Synthetic', 'selected': self.names})
        self.compiled = dict(common, phase='compile', compile=None, output=None)
        self.compilation = self.save('compile', self.compiled)
        self.trusted = self.save('trusted-compile', self.compiled)
        self.candidate = self.save('candidate-export', dict(common, phase='export', compile=self.compilation,
                                   output=self.raw('candidate', self.header, self.rows)))
        frozen = [dict(r, body=['nat', 0]) for r in self.rows]
        self.frozen = self.save('trusted-export', dict(common, phase='export', compile=self.trusted,
                                output=self.raw('trusted', self.header, frozen)))
        self.replay = self.save('replay', dict(common, phase='replay', compile=self.compilation,
                                output=None, code=self.rechecker))
        self.env = dict(profile=self.profile, qualification=self.qual, serializer=self.serializer,
                        additional_imports=[], trusted_module=self.trusted)
        environment = self.save('environment', self.env)
        model = self.save('model', dict(scientific_domain='synthetic', assumptions=[], admissibility=['fixture']))
        inventory = self.save('native-inventory', dict(toolchain=self.toolchain, sources=[self.source], mechanisms=['fixture']))
        review = self.save('trust-review', dict(owner=self.owner, decision='approved', environment=environment,
                           native_inventory=inventory, toolchain=self.toolchain, exporter=self.exporter, rechecker=self.rechecker))
        policy = self.save('policy', dict(native_trust='forbidden', trusted_execution_closure=environment,
                          native_mechanism_inventory=inventory, review=review, permitted=[], forbidden=[]))
        self.types = [self.save('type-' + str(i), dict(expression=r['type'], universes=[], serializer=self.serializer))
                      for i, r in enumerate(self.rows)]
        declarations = [dict(module='Synthetic', declaration=n, declaration_kind='theorem', elaborated_type=t,
                             serializer=self.serializer, target_specification_source=self.source) for n, t in zip(self.names, self.types)]
        target = dict(toolchain=self.toolchain, exporter=self.exporter, rechecker=self.rechecker, trust_policy=policy,
                      environment_closure=environment, declarations=declarations, source_model=model,
                      scientific_domain='synthetic', assumptions=[])
        self.target = self.save('target', target)
        self.exports = []
        for i, (name, type_ref) in enumerate(zip(self.names, self.types)):
            deps = self.save('deps-' + str(i), dict(export_run=self.candidate, declaration=name, trusted_export=self.frozen))
            self.exports.append(self.save('export-' + str(i), dict(source=self.source, module='Synthetic', declaration=name,
                declaration_kind='theorem', target=self.target, environment_closure=environment, exporter=self.exporter,
                serializer=self.serializer, run=self.candidate, universe_parameters=[], elaborated_type=type_ref,
                declaration_dependencies=deps)))
        approval = self.save('approval', dict(target=self.target, decision='approved', owner={'binding': {'actor': 'synthetic-manager'}}))
        closure = self.save('closure', dict(environment=environment, candidate_compile=self.compilation,
                            candidate_export=self.candidate, trusted_export=self.frozen, replay=self.replay))
        gates = {}
        for gate in ('target_match', 'axiom_audit', 'kernel_recheck'):
            value = dict(target=self.target, candidate_export=self.candidate, trusted_export=self.frozen)
            value.update({'run': self.replay, 'modules': ['Synthetic']} if gate == 'kernel_recheck' else
                         {'policy': policy, 'axioms': []} if gate == 'axiom_audit' else {'declarations': self.names})
            gates[gate] = dict(state='passed', applicability='current', evidence=[self.save(gate, value)])
        reviews = {}
        for kind, scopes in [('scientific_review', ['assumptions', 'definitions', 'instances', 'coercions', 'origin', 'domain', 'noncircularity']),
                             ('nonvacuity_review', ['admissible_model', 'hypotheses_satisfied'])]:
            reviews[kind] = [self.save(kind, dict(owner={'binding': {'actor': 'synthetic-reviewer'}}, decision='approved',
                target=self.target, source_model=model, exports=self.exports, scope=scopes, evidence=[model], recovery_claim=False))]
        self.record = self.save('check', dict(target=self.target, admission=self.owner, target_approval=approval,
            toolchain=self.toolchain, exporter=self.exporter, rechecker=self.rechecker, trust_policy=policy,
            input_closure=closure, runs=[self.compilation, self.candidate, self.frozen, self.replay],
            exports=self.exports, **gates, **reviews))

    def ref(self, p):
        return {'path': str(p.relative_to(ROOT)), 'sha256': sha(p)}

    def save(self, name, value):
        p = self.folder / (name + '.json')
        p.write_text(json.dumps(value) + '\n')
        return self.ref(p)

    def raw(self, name, header, rows):
        p = self.folder / (name + '.jsonl')
        p.write_text(''.join(json.dumps(v) + '\n' for v in [header, *rows]))
        return self.ref(p)

    def execution(self, ref, reads=None, *, qualified=True):
        self.calls.append((ref['path'], qualified))
        if self.hook: self.hook(ref)
        run = load_json(reference(ref, reads))
        if run.get('qualification') is not None:
            reference(run['qualification'])
        if run.get('output') is not None:
            reference(run['output'], reads)
        return run, {}, {'synthetic': True}

    def statement(self):
        e = load_json(reference(self.exports[0]))
        return dict(kind='lean_declaration', export=self.exports[0], **{k: e[k] for k in
                    ('source', 'module', 'declaration', 'declaration_kind', 'target')})

    @contextmanager
    def active(self):
        assignment = {'function': 'reviewer', 'fit': {'writes': ['synthetic-candidate']}}
        with ExitStack() as stack:
            for obj, name, replacement in [
                (formal, '_execution', self.execution),
                (formal, '_environment', lambda *a: (self.env, self.compiled, {})),
                (formal, '_leaf', lambda ref, kind, reads=None: load_json(reference(ref, reads))),
                (formal.records, 'leaf', lambda ref, kind, reads=None: load_json(reference(ref, reads))),
                (formal.records, 'target', lambda ref, reads=None: load_json(reference(ref, reads))),
                (formal.records, 'owner', lambda *a, **kw: assignment),
                (formal.records, 'manager_owner', lambda *a, **kw: None),
                (formal, '_owned', lambda *a: (assignment, self.folder)),
                (formal, 'retained_scope', lambda *a: self.folder),
                (run_confined, 'native_profile', lambda ref: load_json(reference(ref))),
            ]:
                stack.enter_context(patch.object(obj, name, side_effect=replacement))
            yield


class ParsedExportReuse(unittest.TestCase):
    def setUp(self):
        self.stack = ExitStack(); self.addCleanup(self.stack.close)
        folder = self.stack.enter_context(tempfile.TemporaryDirectory(prefix='reader-fixture-', dir=WORK))
        self.f = Fixture(Path(folder)); self.stack.enter_context(self.f.active())
        self.parsed = self.stack.enter_context(patch.object(formal, '_declaration', wraps=formal._declaration))
        for module, name in [(subprocess, 'Popen'), (run_confined.NativeSession, 'run'),
                             (formal, 'compile_module'), (formal, 'export_module'), (formal, 'replay_module')]:
            self.stack.enter_context(patch.object(module, name, side_effect=AssertionError('unexpected native/process launch')))

    def test_public_record_reuses_two_parses_and_independent_calls_are_fresh(self):
        observed = []
        original = formal._raw_export
        def watch(*a, **kw):
            observed.append(kw.get('exports'))
            return original(*a, **kw)
        with patch.object(formal, '_raw_export', side_effect=watch):
            for _ in range(2):
                self.assertEqual(formal.validate_record(self.f.record)['status'], 'current')
        self.assertEqual(self.parsed.call_count, 8)  # two rows, two files, two calls
        self.assertEqual(len(self.f.calls), 12)  # four initial and two final executions per public read
        self.assertEqual(len(observed), 4)
        self.assertIsNot(observed[0], observed[2])
        self.assertTrue(all(c == {} for c in observed))

    def test_public_statement_is_fresh_and_clears_after_failure(self):
        seen = []
        original = formal._raw_export
        def watch(*a, **kw):
            seen.append(kw['exports']); return original(*a, **kw)
        with patch.object(formal, '_raw_export', side_effect=watch):
            for _ in range(2): self.assertEqual(formal.validate_statement(self.f.statement())['status'], 'current')
            with patch.object(formal, '_compare_environment', side_effect=RecordError('synthetic_late_failure')):
                with self.assertRaisesRegex(RecordError, 'synthetic_late_failure'): formal.validate_statement(self.f.statement())
        self.assertEqual(self.parsed.call_count, 12)
        self.assertTrue(all(c == {} for c in seen))

    def test_record_failure_clears_and_nested_public_call_has_separate_state(self):
        outer_cache = []; inner_cache = []; nested = False
        original = formal._raw_export
        def watch(*a, **kw):
            nonlocal nested
            (inner_cache if nested else outer_cache).append(kw['exports'])
            result = original(*a, **kw)
            if not nested and len(outer_cache) == 1:
                nested = True
                formal.validate_statement(self.f.statement())
                nested = False
            return result
        with patch.object(formal, '_raw_export', side_effect=watch), patch.object(
                formal, '_exclude_trusted_writes', side_effect=RecordError('synthetic_late_failure')):
            with self.assertRaisesRegex(RecordError, 'synthetic_late_failure'): formal.validate_record(self.f.record)
        self.assertIsNot(outer_cache[0], inner_cache[0])
        self.assertTrue(all(c == {} for c in outer_cache + inner_cache))
        self.assertEqual(self.parsed.call_count, 8)
        self.assertEqual(formal.validate_record(self.f.record)['status'], 'current')
        self.assertEqual(self.parsed.call_count, 12)

    def test_each_hit_rechecks_execution_profile_hash_size_and_read_scope(self):
        for gate, code in [('execution', 'synthetic_execution_changed'), ('profile', 'changed_reference'),
                           ('hash', 'changed_reference'), ('size', 'formal_raw_bound'), ('reads', 'reference_read_scope')]:
            with self.subTest(gate=gate), ExitStack() as stack:
                cache = {}; formal._raw_export(self.f.candidate, exports=cache)
                count = self.parsed.call_count
                run = load_json(reference(self.f.candidate)); path = ROOT / run['output']['path']; raw = path.read_bytes()
                profile_path = ROOT / self.f.profile['path']; profile = profile_path.read_bytes()
                try:
                    if gate == 'execution': stack.enter_context(patch.object(formal, '_execution', side_effect=RecordError(code)))
                    elif gate == 'profile': profile_path.write_bytes(b'{}\n')
                    elif gate == 'hash': path.write_bytes(raw.replace(b'first', b'wrong'))
                    elif gate == 'size': stack.enter_context(patch.object(run_confined, 'native_profile', return_value={'limits': {'staging_output_bytes': len(raw)-1}}))
                    with self.assertRaisesRegex(RecordError, code):
                        formal._raw_export(self.f.candidate, reads=[] if gate == 'reads' else None, exports=cache)
                    self.assertEqual(self.parsed.call_count, count)
                finally:
                    path.write_bytes(raw); profile_path.write_bytes(profile)

    def test_authenticated_pair_reopens_run_qualification_and_output_with_read_scope(self):
        cached = {}
        run, header, rows = formal._raw_export(self.f.candidate, exports=cached)
        proof = (self.f.candidate, run, header, rows)
        accepted = formal._used_export(self.f.candidate, None, cached, proof)
        self.assertIs(accepted[2], rows)
        with self.assertRaisesRegex(RecordError, 'reference_read_scope'):
            formal._used_export(self.f.candidate, [], cached, proof)
        for ref in (run['qualification'], run['output'], self.f.candidate):
            path = ROOT / ref['path']
            old = path.read_bytes()
            try:
                path.write_bytes(old + b' ')
                with self.assertRaisesRegex(RecordError, 'changed_reference'):
                    formal._used_export(self.f.candidate, None, cached, proof)
            finally:
                path.write_bytes(old)
        alternate = self.f.save('alternate-execution', run)
        checked = formal._used_export(alternate, None, cached, proof)
        self.assertIsNot(checked[2], rows)
        self.assertIn((alternate['path'], True), self.f.calls)

    def test_last_execution_recheck_runs_after_protected_scope(self):
        for which in ('output', 'qualification', 'execution'):
            with self.subTest(which=which):
                run = load_json(reference(self.f.candidate))
                changed = self.f.candidate if which == 'execution' else run[which]
                path = ROOT / changed['path']
                before = path.read_bytes()

                def late_change(*args):
                    path.write_bytes(before + b' ')

                try:
                    with patch.object(formal, '_exclude_trusted_writes', side_effect=late_change):
                        with self.assertRaisesRegex(RecordError, 'changed_reference'):
                            formal.validate_record(self.f.record)
                finally:
                    path.write_bytes(before)

    def test_changed_request_output_and_foreign_run_do_not_alias(self):
        cache = {}; formal._raw_export(self.f.candidate, exports=cache)
        run = load_json(reference(self.f.candidate)); other = self.f.save('foreign-run', run)
        formal._raw_export(other, exports=cache)
        self.assertEqual(self.parsed.call_count, 4)
        changed = dict(run, request=dict(run['request'], selected=['Synthetic.absent']))
        with patch.object(formal, '_execution', return_value=(changed, {}, {})):
            with self.assertRaisesRegex(RecordError, 'formal_import_load_mode'): formal._raw_export(other, exports=cache)
        bad_output = self.f.raw('other-output', dict(self.f.header, scope='qualification-selected'), self.f.rows)
        with patch.object(formal, '_execution', return_value=(dict(run, output=bad_output), {}, {})):
            with self.assertRaisesRegex(RecordError, 'formal_probe_export_not_proof'): formal._raw_export(other, exports=cache)
        self.assertEqual(len(cache), 2)

    def test_unqualified_mode_standalone_reads_and_eviction_remain_separate(self):
        cache = {}
        formal._raw_export(self.f.candidate, exports=cache)
        formal._raw_export(self.f.candidate, qualified=False, exports=cache)
        formal._raw_export(self.f.frozen, exports=cache)
        self.assertEqual(len(cache), 2)
        formal._raw_export(self.f.candidate, exports=cache)  # evicted first entry
        formal._raw_export(self.f.candidate)
        formal._raw_export(self.f.candidate)
        self.assertEqual(self.parsed.call_count, 12)

    def test_partial_failure_is_never_cached_and_original_parser_predicates_hold(self):
        cases = [('duplicate-key', None, 'formal_raw_duplicate_key'),
                 ('nonfinite', None, 'formal_raw_nonfinite'),
                 ('line-bound', None, 'formal_raw_line_bound'),
                 ('coverage', dict(self.f.header, owned_declarations=[]), 'formal_module_coverage'),
                 ('missing', dict(self.f.header, missing=['Synthetic.first']), 'formal_missing_declaration_report'),
                 ('name', self.f.header, 'formal_name_identity_mismatch'),
                 ('closure', self.f.header, 'formal_dependency_closure_incomplete')]
        run = load_json(reference(self.f.candidate))
        for label, header, code in cases:
            with self.subTest(label=label):
                rows = copy.deepcopy(self.f.rows)
                if label == 'name': rows[-1]['name_structure'] = ['str', ['anonymous'], 'wrong']
                if label == 'closure': rows[-1]['dependencies'] = ['Synthetic.absent']
                raw = self.f.raw('bad-' + label, header or self.f.header, rows)
                p = ROOT / raw['path']
                if label == 'duplicate-key': p.write_bytes(p.read_bytes().replace(b'"kind":', b'"kind":"duplicate","kind":', 1))
                elif label == 'nonfinite': p.write_bytes(p.read_bytes().replace(b'"trustLevel": 0', b'"trustLevel": NaN'))
                elif label == 'line-bound': p.write_bytes(b' ' * (formal.RAW_LINE_BYTES + 1))
                bad = dict(run, output=self.f.ref(p)); cache = {}
                with patch.object(formal, '_execution', return_value=(bad, {}, {})):
                    for _ in range(2):
                        with self.assertRaisesRegex(RecordError, code): formal._raw_export(self.f.candidate, exports=cache)
                        self.assertEqual(cache, {})


if __name__ == '__main__': unittest.main()
