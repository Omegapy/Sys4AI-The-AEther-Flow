"""Read the exact historical family and formal evidence with selected delivery code."""
import importlib.util
import json
from pathlib import Path
import stat
import sys
from unittest.mock import patch

root = Path.cwd()
work = Path(__file__).resolve().parent
task = work.parents[2]
sys.path.insert(0, str(root / 'tools/physics'))
from source_records import load_json, reference
import formal_check
import native_pdf
import run_confined
import validate_delivery


def read_selected(path):
    spec = importlib.util.spec_from_file_location('native_delivery', path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


staged = '--staged' in sys.argv
source = work / 'staged' if staged else root
delivery = read_selected(source / 'tools/physics/native_delivery.py')
diagnosis = load_json(task / 'manager/g2-task007-native-reader-revalidation.json')
prior = diagnosis['retained_family']
manifest, record = map(reference, (prior['manifest'], prior['record']))
projector_manifest = root / 'Research/Problems/observer-rest-projector/migration-v2/research-manifest.json'
projector = load_json(projector_manifest)['documents'][0]['delivery']
pilot_manifest, pilot_record = map(reference, (projector['manifest'], projector['record']))
inventory = load_json(reference(diagnosis['sources']['retained_formal_inventory']))
sample = inventory['calls'][0]


def forbidden(*args, **kwargs):
    raise AssertionError('A retained reader attempted to launch a native job.')


with patch.object(run_confined.NativeSession, 'run', side_effect=forbidden), \
     patch.object(native_pdf.PDFSession, 'run', side_effect=forbidden):
    family = validate_delivery.freshness(manifest, prior['binding'], checkpoint='final_delivery', record_path=record)
    pointer = validate_delivery.freshness(manifest, prior['binding'], checkpoint='final_delivery')
    assert family == pointer and (family['status'], family['documents'], family['reviewed_pages']) == ('historical', 9, 118)
    assert not family['current_qualification'] and not family['write_lease']
    pilot = validate_delivery.freshness(pilot_manifest, load_json(pilot_record)['owner'],
                                        checkpoint='final_delivery', record_path=pilot_record)
    assert pilot['status'] == 'stale_or_blocked' and pilot['code'] == 'delivery_implementation_changed', pilot
    formal = formal_check.validate_record(sample['receipt'])
    statement = formal_check.validate_statement(sample['exports'][0])
    assert formal['status'] == 'current' and formal['record'] == sample['receipt']
    assert statement['status'] == 'current' and statement['statement'] == sample['exports'][0]
    assert statement['proof'] == 'unverified'
    range_path = source / 'tools/physics/native_pdf_range.py'
    route = native_pdf._ref(range_path)
    assert stat.S_IMODE(range_path.stat().st_mode) == 0o644
    if not staged:
        owner = native_pdf._range_adapter(route)
        profile, profile_roots = owner._environment()
        assert profile['range_adapter'] == route and profile['runner'] == native_pdf.RUNNER
        fresh_route = {'reference': route, 'role': profile['kind'], 'schema_version': profile['schema_version'],
                       'inventory_roots': [str(path) for path in profile_roots],
                       'render': profile['render'], 'limits': profile['limits']}
    else:
        fresh_route = {'reference': route, 'status': 'staged'}

print(json.dumps({'range_owner': fresh_route, 'retained_family': family, 'retained_projector': pilot,
                  'retained_formal': formal, 'retained_statement': statement,
                  'native_processes': 0, 'fresh_qualification': False}, indent=2))
