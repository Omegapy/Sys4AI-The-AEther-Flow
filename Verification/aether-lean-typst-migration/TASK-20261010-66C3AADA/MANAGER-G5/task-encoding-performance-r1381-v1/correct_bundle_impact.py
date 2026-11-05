"""Retain v1; include renewal outputs and minimize the app-pin byte delta."""
from pathlib import Path
import copy
import difflib
import hashlib
import json

STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
def ref(path): return {'path': path.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
def save(name, value):
    path = STAGE / name
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = value if type(value) is bytes else (json.dumps(value, indent=2) + '\n').encode()
    with path.open('xb') as stream: stream.write(raw)
    return ref(path)
def refs(value):
    found = []
    if type(value) is dict:
        if type(value.get('path')) is str and type(value.get('sha256')) is str:
            found.append({'path': value['path'], 'sha256': value['sha256']})
        for v in value.values(): found.extend(refs(v))
    elif type(value) is list:
        for v in value: found.extend(refs(v))
    return found

oldpath = STAGE / 'bundle-manifest.json'
assert ref(oldpath)['sha256'] == '595a37ddb92aac58f0bd766d8692e9096479fc4f28c71520f49fefb49f65d544'
old = json.loads(oldpath.read_bytes())
new = copy.deepcopy(old)
app = next(row for row in new['changes'] if row['phase'] == 'app_input_publication')
prior = (ROOT / app['path']).read_bytes()
assert hashlib.sha256(prior).hexdigest() == app['expected_sha256']
before = b'2919cdce07167ce98018d1a03de48dad293a7c409cf21f3f470ac99cf95cc246'
after = b'68fda1b3ce16b0154d5254954de52df7bc2440176531f095fb9f9c6e313c6e57'
assert prior.count(before) == 1
candidate = prior.replace(before, after)
assert json.loads(candidate) == json.loads((ROOT / app['candidate']['path']).read_bytes())
app['candidate'] = save('bundle-v2/' + app['path'], candidate)
app['sha256'] = app['candidate']['sha256']
app['diff'] = save('diffs/app-v2.diff', ''.join(difflib.unified_diff(prior.decode().splitlines(True), candidate.decode().splitlines(True),
                              fromfile='installed/' + app['path'], tofile='candidate/' + app['path'])).encode())
installation = next(row for row in new['preserved'] if row['path'] == 'control_records/collaboration-installation.json')
new['preserved'].remove(installation)
assert ref(ROOT / installation['path']) == installation
new['pre_renewal_installation'] = installation
new['installation_preimage_copy'] = save('collaboration-installation-before.json', (ROOT / installation['path']).read_bytes())
control = 'control_records/ontology/guard-bootstrap/'
outputs = [
    {'path': installation['path'], 'kind': 'existing installation record replaced by supported exact renewal', 'preimage_sha256': installation['sha256']},
    {'path': 'control_records/collaboration-installation-history/' + installation['sha256'] + '.json', 'kind': 'exact retained pre-renewal bytes'},
    {'path': 'control_records/.collaboration-installation.lock', 'kind': 'existing owner lock'},
    {'path': control + new['operation_id'] + '-intent.json', 'kind': 'normal repair exact accepted intent'},
    {'path': control + new['operation_id'] + '-receipt.json', 'kind': 'normal repair completion receipt'},
    {'path': 'control_records/ontology/publication.lock', 'kind': 'existing owner lock'},
]
for output in outputs:
    path = ROOT / output['path']
    output['observed_preimage'] = ref(path) if path.exists() else None
    if 'intent' in output['kind'] or 'completion receipt' in output['kind']:
        assert output['observed_preimage'] is None
new['derived_outputs'] = outputs
paths = {row['path'] for row in new['changes']} | {row['path'] for row in outputs}
oldimpact = json.loads((ROOT / old['impact']['path']).read_bytes())
common = json.loads((ROOT / oldimpact['common_packet']['path']).read_bytes())
assert ref(ROOT / oldimpact['common_packet']['path']) == oldimpact['common_packet']
common_refs = refs(common)
identities = []
for shard in oldimpact['identity_shards']:
    assert ref(ROOT / shard['path']) == shard
    identities.extend(json.loads((ROOT / shard['path']).read_bytes()))
matches_common = [row for row in common_refs if row['path'] in paths]
matches_identity = [row for row in identities if row['path'] in paths]
impact = copy.deepcopy(oldimpact)
impact.update(predecessor=old['impact'], complete_fixed_and_derived_paths=sorted(paths),
              changed_path_matches_in_explicit_common_refs=matches_common, affected_observed_rows=matches_identity,
              correction='V1 covered only seven fixed source/binding paths. This successor also covers the six explicit renewal/intent/receipt/lock destinations; it does not call the replaced installation record preserved.')
new['impact'] = save('affected-input-scope-v2.json', impact)
preview = json.loads((STAGE / 'supported-preview.json').read_bytes())
expected = [{**{key: row[key] for key in ('path', 'expected_sha256', 'sha256')},
             'content': (ROOT / row['candidate']['path']).read_text()}
            for row in new['changes'] if row['phase'] == 'normal_guard_repair']
assert preview['payload']['changes'] == expected
new['retained_exact_normal_preview'] = ref(STAGE / 'supported-preview.json')
new['retained_preview_result'] = ref(STAGE / 'preview-result.json')
new['retained_provider_test'] = ref(STAGE / 'provider-bundle-result.json')
new['lineage'] = {'predecessor': ref(oldpath), 'correction_source': ref(Path(__file__)),
                  'app_json_value_equality_to_tested_v1': True, 'normal_preview_payload_unchanged': True,
                  'prior_wrapper_terminal': {'session_id': 21030, 'initial_chunk': 'c507e1', 'final_chunk': '281fda', 'exit_code': 0}}
binding = save('bundle-manifest-v2.json', new)
print(json.dumps({'status': 'corrected_preparation_only', 'manifest': binding, 'impact': new['impact'],
                  'exact_path_count': len(paths), 'common_matches': len(matches_common), 'identity_matches': len(matches_identity),
                  'app_candidate': app['candidate']}))
