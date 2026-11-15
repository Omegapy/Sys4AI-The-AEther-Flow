"""Focused native PID ownership regressions; these do not qualify a host."""
from pathlib import Path
import copy
import hashlib
import json
import sys
import tempfile
import unittest
from unittest.mock import patch, Mock
from contextlib import contextmanager

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'tools/physics'))
from run_confined import native_owned_snapshot,native_observation_context,native_ref
from source_records import ROOT,RecordError,load_json,reference
import formal_check

WORK=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE'

CURRENT = WORK.parent / 'G6-NATIVE-CUTOVER-QUALIFICATION-WORKER'
OBSERVATION={'path':str((CURRENT/'qualification-v1/lean_boundary-run.json').relative_to(ROOT)),
             'sha256':'6eca39910c74c11ccf2668d9d7e21c1428bfa63e54b87f54043a222a0d244e11'}
IMPORT={'path':str((CURRENT/'qualification-v1/import-qualification.json').relative_to(ROOT)),
        'sha256':'9bb7b801b4a13a070700f3926571253bf05a6152b736301fe405b9abf435926b'}

class NativeOwnership(unittest.TestCase):
    def test_reused_leader_cannot_adopt_unrelated_children(self):
        original={'pid':12,'ppid':1,'start':[100,2]}
        reused={'pid':12,'ppid':1,'start':[101,5]}
        unrelated_child={'pid':18,'ppid':12,'start':[101,6]}
        self.assertEqual(native_owned_snapshot({12:reused,18:unrelated_child},{12:original}),{})

    def test_matching_descendant_survives_leader_reap(self):
        original={'pid':12,'ppid':1,'start':[100,2]}
        child={'pid':18,'ppid':12,'start':[100,6]}
        adopted=dict(child,ppid=1)
        grandchild={'pid':22,'ppid':18,'start':[101,7]}
        actual=native_owned_snapshot({18:adopted,22:grandchild},{12:original,18:child})
        self.assertEqual(set(actual),{18,22})


class StoredEvidence(unittest.TestCase):
    def test_actual_observation_rejects_rehashed_policy_and_shadow_environment(self):
        # Retained actual native observation, not a synthetic successful run.
        row=load_json(reference(OBSERVATION))
        native_observation_context(row,row['profile'])
        for key in ('policy','HOME','LEAN_PATH'):
            changed=copy.deepcopy(row)
            if key=='policy':
                changed['policy']='(version 1)(allow default)'
                changed['policy_sha256']=hashlib.sha256(changed['policy'].encode()).hexdigest()
            else:changed['environment'][key]=str(WORK/'candidate-shadow')
            with self.subTest(key=key),self.assertRaisesRegex(RecordError,'native_observation_context_changed'):
                native_observation_context(changed,changed['profile'])

    def test_nested_trusted_source_is_protected_and_admission_is_a_leaf(self):
        with tempfile.TemporaryDirectory(prefix='trusted-closure-',dir=WORK) as temporary:
            folder=Path(temporary);source=folder/'Shared.lean';source.write_text('def shared := 1\n')
            # An admission includes unrelated Task history. It must not be walked.
            admission=folder/'admission.json';admission.write_text(json.dumps({'unrelated':{'path':'does-not-exist','sha256':'0'*64}}))
            imported=folder/'imported.json';imported.write_text(json.dumps({'sources':[native_ref(source)],
                'owner':{'binding':{},'admission':native_ref(admission),'baseline':'a'*64}}))
            environment=folder/'environment.json';environment.write_text(json.dumps({'additional_imports':[native_ref(imported)]}))
            refs=formal_check._trusted_references([native_ref(environment)])
            self.assertIn(native_ref(source),refs)
            with self.assertRaisesRegex(RecordError,'formal_trusted_write_overlap'):
                formal_check._exclude_trusted_writes({'fit':{'writes':[str(source.relative_to(ROOT))]}},refs)


class UnifiedObjectView(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        evidence=load_json(reference(IMPORT))
        cls.profile=evidence['profile'];cls.refs=[evidence[key] for key in ('compilation','control_run')]
        cls.compilations=[formal_check._execution(r,qualified=False)[0] for r in cls.refs]
        cls.owner=cls.compilations[0]['owner']

    @contextmanager
    def view(self):
        with tempfile.TemporaryDirectory(prefix='r2-object-view-',dir=CURRENT) as temporary:
            folder=Path(temporary);stage=folder/'stage';stage.mkdir()
            ref,copies,_=formal_check._make_object_view(folder,self.owner,self.refs,self.compilations,self.profile,stage)
            try:yield folder,stage,ref,copies
            finally:
                for path in [folder,*folder.rglob('*')]:
                    if path.is_dir() and not path.is_symlink():path.chmod(0o755)

    def check(self,ref,stage):
        return formal_check._object_view(ref,self.refs,self.compilations,self.profile,self.owner,stage)

    def test_current_view_read_is_pure_and_preserves_exact_bytes(self):
        with self.view() as (_,stage,ref,copies),patch('run_confined.NativeSession.run',side_effect=AssertionError('native execution from read')):
            value,actual=self.check(ref,stage)
            self.assertEqual(actual,copies)
            for row in value['entries']:
                self.assertEqual(reference(row['source']).read_bytes(),reference(row['copy']).read_bytes())

    def test_mapping_module_tamper_rejected(self):
        with self.view() as (folder,stage,ref,_):
            value=load_json(reference(ref));value['entries'][0]['module']='ViewProbe.Wrong'
            bad=formal_check._write_once(folder/'tampered.json',value)
            with self.assertRaisesRegex(RecordError,'formal_view_mapping_changed'):self.check(bad,stage)

    def test_changed_copy_rejected_without_changing_source(self):
        with self.view() as (_,stage,ref,copies):
            source=reference(load_json(reference(ref))['entries'][0]['source']);before=source.read_bytes()
            path=reference(copies[0]);path.chmod(0o644);path.write_bytes(b'altered copy');path.chmod(0o444)
            with self.assertRaisesRegex(RecordError,'changed_reference'):self.check(ref,stage)
            self.assertEqual(source.read_bytes(),before)

    def test_symlink_substitution_rejected(self):
        with self.view() as (_,stage,ref,copies):
            path=reference(copies[0]);path.parent.chmod(0o755);path.unlink()
            path.symlink_to(reference(load_json(reference(ref))['entries'][0]['source']))
            with self.assertRaisesRegex(RecordError,'symlink'):self.check(ref,stage)

    def test_candidate_staging_overlap_rejected(self):
        with self.view() as (_,_,ref,_):
            root=ROOT/load_json(reference(ref))['root']
            with self.assertRaisesRegex(RecordError,'formal_view_write_overlap'):self.check(ref,root)

    def test_actual_compilation_duplicate_module_and_wrong_filename_rejected(self):
        source=self.compilations[0]
        with self.assertRaisesRegex(RecordError,'formal_view_module_collision'):
            formal_check._view_sources([source,source],self.profile)
        wrong=copy.deepcopy(source);wrong['request']['module']='ViewProbe.Wrong'
        with self.assertRaisesRegex(RecordError,'formal_view_module_object_mismatch'):
            formal_check._view_sources([wrong],self.profile)


class HistoricalEdition(unittest.TestCase):
    def test_prior_observation_cannot_assert_live_native_runtime(self):
        row=load_json(WORK/'round5-probe-lean.json')
        with self.assertRaisesRegex(RecordError,'native_runtime_selection'):
            native_observation_context(row,row['profile'])

    def test_prior_engineering_objects_are_not_active_qualification(self):
        evidence=load_json(WORK/'round5-operational-result.json')
        with self.assertRaisesRegex(RecordError,'formal_toolchain_selection'):
            formal_check._execution(evidence['compilations'][0],qualified=False)


class TrustedReferenceRecognition(unittest.TestCase):
    def test_actual_reference_schema_is_data(self):
        schema=native_ref(ROOT/'tools/physics/schema/formal-runtime-v1.json')
        with patch('run_confined.NativeSession.run',side_effect=AssertionError('native execution from read')):
            self.assertEqual(formal_check._trusted_references([schema]),[schema])

    def test_enriched_reference_preserves_nested_reference_and_write_exclusion(self):
        with tempfile.TemporaryDirectory(prefix='trusted-reference-',dir=WORK) as temporary:
            folder=Path(temporary);a=folder/'a.txt';b=folder/'b.txt'
            a.write_text('a');b.write_text('b')
            schema=load_json(ROOT/'tools/physics/schema/formal-runtime-v1.json')['$defs']['reference']['properties']
            value={'schema_properties':schema,'inventory':dict(native_ref(a),bytes=1,related={'source':native_ref(b)})}
            root=formal_check._write_once(folder/'inventory.json',value)
            actual=formal_check._trusted_references([root])
            self.assertEqual({x['path'] for x in actual},{root['path'],native_ref(a)['path'],native_ref(b)['path']})
            with patch.object(formal_check,'_trusted_references',side_effect=AssertionError('closure recomputed per owner')):
                with self.assertRaisesRegex(RecordError,'formal_trusted_write_overlap'):
                    formal_check._exclude_trusted_writes({'fit':{'writes':[str(b.relative_to(ROOT))]}},actual)

    def test_malformed_reference_candidates_remain_fail_closed(self):
        for value,code in [({'path':{},'sha256':'0'*64},'path_syntax'),
                           ({'path':'source.txt','sha256':{}},'reference_digest'),
                           ({'path':17,'sha256':[]},'path_syntax'),
                           ({'path':'source.txt','sha256':'invalid'},'reference_digest')]:
            with self.subTest(value=value),tempfile.TemporaryDirectory(prefix='malformed-reference-',dir=WORK) as temporary:
                root=formal_check._write_once(Path(temporary)/'nested.json',{'inventory':dict(value,bytes=1)})
                with self.assertRaisesRegex(RecordError,code):formal_check._trusted_references([root])


class SelectedOutputLimits(unittest.TestCase):
    @contextmanager
    def profile(self, limit, *, memory=None):
        # Use the exact selected four-module fixture without changing its bytes.
        from run_confined import NATIVE_DEFAULTS
        profile=load_json(reference({
            'path':'control_records/physics/native-profiles/human-authorized-four-module-v1-r12.json',
            'sha256':'8984d585eaf3725d9da7b77a6faabba61f2ba5c363a3a4af81985e130ff96a01',
        }))
        profile['runner']=native_ref(ROOT/'tools/physics/run_confined.py')
        profile['purpose']='initial_qualification'
        profile['limits']=dict(NATIVE_DEFAULTS,staging_output_bytes=limit)
        if memory is not None:
            profile['limits']['observed_rss_bytes']=memory
        with tempfile.TemporaryDirectory(prefix='selected-output-',dir=WORK) as temporary:
            yield formal_check._write_once(Path(temporary)/'profile.json',profile)

    def test_default_interim_and_selected_profile_limits(self):
        from run_confined import native_profile,NATIVE_DEFAULTS,NATIVE_MAXIMA
        self.assertEqual(NATIVE_DEFAULTS['staging_output_bytes'],128 << 20)
        self.assertEqual(NATIVE_MAXIMA['staging_output_bytes'],2_000_000_000)
        for limit in (128 << 20,256 << 20,2_000_000_000):
            with self.subTest(limit=limit),self.profile(limit) as ref:
                self.assertEqual(native_profile(ref)['limits'],dict(NATIVE_DEFAULTS,staging_output_bytes=limit))
        self.assertEqual(formal_check.OBJECT_VIEW_BYTES,128 << 20)

    def test_profile_above_authorized_ceiling_is_rejected(self):
        from run_confined import native_profile
        with self.profile(2_000_000_001) as ref:
            with self.assertRaisesRegex(RecordError,'native_limit_ceiling'):native_profile(ref)

    def test_selected_memory_ceiling_preserves_native_default(self):
        from run_confined import native_profile,NATIVE_DEFAULTS,NATIVE_MAXIMA
        self.assertEqual(NATIVE_DEFAULTS['observed_rss_bytes'],4 << 30)
        self.assertEqual(NATIVE_MAXIMA['observed_rss_bytes'],8 << 30)
        for memory in (4 << 30,8 << 30):
            with self.subTest(memory=memory),self.profile(2_000_000_000,memory=memory) as ref:
                limits=dict(NATIVE_DEFAULTS,staging_output_bytes=2_000_000_000,observed_rss_bytes=memory)
                self.assertEqual(native_profile(ref)['limits'],limits)

    def test_profile_above_authorized_memory_ceiling_is_rejected(self):
        from run_confined import native_profile
        with self.profile(2_000_000_000,memory=(8 << 30)+1) as ref:
            with self.assertRaisesRegex(RecordError,'native_limit_ceiling'):native_profile(ref)

    def test_raw_reader_uses_selected_profile_before_opening_output(self):
        # Execution and output size are isolated; profile validation is real.
        # Reaching the parser is not proof acceptance or a giant native export.
        cases=[(128 << 20,128 << 20,False),(128 << 20,(128 << 20)+1,True),
               (256 << 20,129 << 20,False),(256 << 20,256 << 20,False),
               (256 << 20,(256 << 20)+1,True),
               (2_000_000_000,2_000_000_000,False),(2_000_000_000,2_000_000_001,True)]
        for limit,size,rejected in cases:
            with self.subTest(limit=limit,size=size),self.profile(limit) as profile:
                run={'phase':'export','request':{},'profile':profile,'output':{}}
                path=Mock();path.stat.return_value.st_size=size
                path.open.side_effect=RuntimeError('reached bounded parser')
                with patch.object(formal_check,'_execution',return_value=(run,{},None)),patch.object(formal_check,'reference',return_value=path):
                    if rejected:
                        with self.assertRaisesRegex(RecordError,'formal_raw_bound'):formal_check._raw_export({})
                        path.open.assert_not_called()
                    else:
                        with self.assertRaisesRegex(RuntimeError,'reached bounded parser'):formal_check._raw_export({})

    def test_supervisor_forwards_selected_per_file_limit(self):
        # Exercise the actual launch callback without launching or writing 2 GB.
        import run_confined as native
        def inspect_launch(*args, **kwargs):
            kwargs['preexec_fn']()
            raise RuntimeError('launch inspected without execution')
        with self.profile(2_000_000_000) as ref:
            limits=native.native_profile(ref)['limits']
            with patch.object(native.resource,'setrlimit') as setlimit,patch.object(native.subprocess,'Popen',side_effect=inspect_launch):
                with self.assertRaisesRegex(RuntimeError,'launch inspected without execution'):
                    native._supervise_native([],{},cwd=WORK,staging=WORK,limits=limits,timeout=limits['total_seconds'])
                setlimit.assert_any_call(native.resource.RLIMIT_FSIZE,(2_000_000_000,2_000_000_000))

class CanonicalNameKeys(unittest.TestCase):
    def test_name_kinds_and_reserved_literal_components_do_not_alias(self):
        root=['str',['anonymous'],'NameProbe']
        trees=[['anonymous'],['str',['anonymous'],'@']]
        trees += [['str',root,s] for s in ('right»edge','7','#7','a.b','', '%', '%2E', '?target', '@')]
        trees += [['num',root,7],['str',['str',root,'a'],'b']]
        keys=[formal_check._name_key(tree) for tree in trees]
        self.assertEqual(len(keys),len(set(keys)))
        for tree,key in zip(trees,keys):
            with self.subTest(key=key):self.assertEqual(formal_check._name_from_key(key),tree)
        self.assertEqual(formal_check._name_key(['str',['str',['anonymous'],'Nat'],'add']),'Nat.add')
        self.assertEqual(formal_check._name_key(['str',root,'right»edge']),'NameProbe.right»edge')

    def test_malformed_noncanonical_duplicate_and_nonname_requests_fail(self):
        for key in ('','a..b','a.','.a','#01','#-1','a.#','a.%2e','a.%GG','a.?','a.@'):
            with self.subTest(key=key),self.assertRaises(RecordError):formal_check._name_from_key(key)
        for tree in (['zero'],['str',['sort',['zero']],'x'],['num',['anonymous'],True],['anonymous','x']):
            with self.subTest(tree=tree),self.assertRaises(RecordError):formal_check._name_key(tree)
        for selected in (['x','?x'],['?'],[['str',['anonymous'],'x']]):
            with self.subTest(selected=selected),self.assertRaises(RecordError):formal_check._selected_names(selected)

    def test_declaration_key_must_match_actual_structure(self):
        root=['str',['anonymous'],'NameProbe'];tree=['str',root,'#7']
        row={'name':'NameProbe.%237','name_structure':tree,'kind':'theorem',
             'universes':[],'universe_names':[],'type':['const',['str',['anonymous'],'True'],[]],
             'body':['const',['str',['str',['anonymous'],'True'],'intro'],[]],
             'origin':'NameProbe','unsafe':False,'partial':False,'extra':{'all':['NameProbe.%237']},
             'dependencies':['True','True.intro']}
        formal_check._declaration(row)
        changed=copy.deepcopy(row);changed['name']='NameProbe.#7'
        with self.assertRaisesRegex(RecordError,'formal_name_identity_mismatch'):formal_check._declaration(changed)

    def test_helper_requires_exact_explicit_absence_and_protected_semantics(self):
        helper='NameProbe.right»edge';target='NameProbe.target'
        actual={target:{'kind':'theorem','body':['proof'],'dependencies':[helper],'unsafe':False,'partial':False},
                helper:{'kind':'theorem','body':['proof'],'dependencies':[],'unsafe':False,'partial':False}}
        frozen={target:dict(actual[target],body=['placeholder'],dependencies=[])}
        ah={'module':'NameProbe','missing':[],'owned_declarations':[target,helper]}
        fh={'module':'NameProbe','missing':[helper],'owned_declarations':[target]}
        formal_check._compare_environment(ah,actual,fh,frozen,{target})
        with self.assertRaisesRegex(RecordError,'formal_unauthenticated_dependency'):
            formal_check._compare_environment(ah,actual,dict(fh,missing=['@']),frozen,{target})
        changed=copy.deepcopy(frozen);changed[target]['kind']='definition'
        with self.assertRaisesRegex(RecordError,'formal_dependency_semantics_changed'):
            formal_check._compare_environment(ah,actual,fh,changed,{target})


if __name__=='__main__':unittest.main()
