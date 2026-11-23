"""Prepare or reopen one exact family package through the admitted review owner."""

import hashlib
import json
from pathlib import Path
import sys

import edition_delivery as builds
import edition_records as edition
import edition_review as review
import records_v2 as legacy
from source_records import ROOT, local_path


def operate(binding, selection_path, work):
    ledger = review._Ledger(binding)
    scope = ledger.stage(review.PREPARE_STEPS)
    selection = review._ref(selection_path, ledger.reads)
    assert selection in ledger.actor['context']
    value = edition._read_ref(selection, ledger.reads)
    assert (value['execution'], value['generation']) == (binding['execution'], binding['generation'])
    assert tuple(row['work_id'] for row in value['rows']) == tuple(legacy.FAMILY_OUTPUTS)
    row, = [item for item in value['rows'] if item['work_id'] == work]
    assert row['candidate'] in ledger.actor['context']
    manifest = review._ref(row['manifest'], ledger.reads)
    candidate = review._ref(row['candidate'], ledger.reads)
    assert row['builder']['actor'] != binding['actor']
    carried = row.get('retained_package')
    if carried is None:
        prepared = review.prepare_package(ROOT / manifest['path'], binding, ROOT / candidate['path'])
        assert prepared['status'] == 'ready_for_independent_review' and prepared['candidate'] == candidate
        package = prepared['record']
    else:
        assert carried in ledger.actor['context']
        package = review._ref(carried, ledger.reads)
        assert package == carried
        prepared = None
    handoff = review.freshness(manifest, binding, checkpoint='review_handoff', record_path=package)
    assert handoff['status'] == 'current' and handoff['review_state'] == 'ready_for_assigned_review'
    assert handoff['candidate'] == candidate and handoff['record'] == package
    ledger.unchanged()
    folder = local_path(Path(scope) / 'package-checks' / f"{row['position']:02d}")
    with builds._lock(folder):
        checked = builds._keep(folder / 'owner-observations.json', {
            'execution': binding['execution'], 'generation': binding['generation'],
            'task_revision': ledger.task['revision'], 'task_sha256': hashlib.sha256(ledger.raw).hexdigest(),
            'binding': binding, 'selection': selection, 'position': row['position'], 'work_id': work,
            'builder': row['builder'], 'manifest': manifest, 'candidate': candidate, 'package': package,
            'prepared': prepared, 'preparer_review_handoff': handoff,
            'retained_observation': row.get('retained_observation'),
        })
    return {'work_id': work, 'package': package, 'observed': checked}


if __name__ == '__main__':
    raw_binding, selection_path, work = sys.argv[1:]
    print(json.dumps(operate(json.loads(raw_binding), selection_path, work)), flush=True)
