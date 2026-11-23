"""Read the actual installed dispatcher, scope, and unchanged legacy files."""
import hashlib
import inspect
import json
import os
from pathlib import Path
import stat
import sys

root = Path.cwd()
scope = Path(__file__).resolve().parent
sys.path.insert(0, str(root / 'tools/physics'))
import native_delivery
from source_records import admitted_scope, load_json, reference, task_record
from validate_delivery import freshness


def ref(path):
    path = Path(path).resolve()
    return {'path': path.relative_to(root).as_posix(),
            'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}


adoption = json.loads((scope / 'adoption-readback.json').read_bytes())
stage = load_json(reference(adoption['stage']))
active = task_record(adoption['binding'])
a = active['orchestration']['assignments'][adoption['binding']['assignment']]
assert active['revision'] == adoption['revision']
assert a['state'] == 'active' and a['baseline'] == stage['baseline']['sha256']
assert admitted_scope(adoption['binding']) == scope
assert all(ref(row['path']) == row for row in stage['protected_pins'])
assert all(ref(row['path'])['sha256'] == row['sha256'] for row in a['context'])
proof = scope.parents[1] / 'manager/g2-publication-protected-live-preimages.json'
protected = json.loads(proof.read_bytes())
assert not os.path.lexists(protected['expected_absent'])
for image in protected['prior_active_files']:
    path = root / image['path']
    assert (path.stat().st_size, stat.S_IMODE(path.stat().st_mode), ref(path)['sha256']) == (
        image['bytes'], image['mode'], image['sha256'])
for image in stage['files']:
    path = root / image['live_path']
    assert ref(path)['sha256'] == image['staged']['sha256']
    assert stat.S_IMODE(path.stat().st_mode) == image['target_mode']
pub = root / 'tools/physics/edition_publication.py'
names = ('publish', 'freshness', 'family_freshness')
origins = {name: ref(inspect.getsourcefile(
    native_delivery._edition_delegate('edition_publication', name))) for name in names}
assert all(origins[name] == ref(pub) for name in names)
family_record = native_delivery._RETAINED_FAMILY
family_manifest = reference(native_delivery._RETAINED_FAMILY_MANIFEST)
family = freshness(family_manifest, load_json(family_manifest)['owner'],
                   checkpoint='final_delivery', record_path=reference(family_record))
assert (family['status'], family['documents'], family['reviewed_pages']) == ('historical', 9, 118)
prior = root / 'Research/Problems/observer-rest-projector/migration-v2/research-manifest.json'
pilot = load_json(prior)
old = next(row['delivery'] for row in pilot['documents'] if row['document_id'] == 'observer-rest-projector-pilot')
manifest = reference(old['manifest'])
observed = freshness(manifest, load_json(manifest)['owner'],
                     checkpoint='final_delivery', record_path=reference(old['record']))
assert observed['status'] == 'stale_or_blocked' and observed['code'] == 'delivery_implementation_changed'
alias = prior.parent / 'observer-rest-projector-pilot.pdf'
assert alias.read_bytes() == reference(old['pdf']).read_bytes()
assert task_record(adoption['binding']) == active
print(json.dumps({'scope': scope.relative_to(root).as_posix(), 'revision': active['revision'],
                  'origins': origins, 'applied_files': adoption['changes'], 'preserved': ref(proof),
                  'verified_absent': protected['expected_absent'],
                  'retained_family': family, 'retained_pilot': observed,
                  'prior_pilot_record': ref(prior), 'prior_pilot_pdf': old['pdf'],
                  'prior_pilot_alias': ref(alias),
                  'prior_pilot_documents': [row['document_id'] for row in pilot['documents']]},
                 indent=2, sort_keys=True))
