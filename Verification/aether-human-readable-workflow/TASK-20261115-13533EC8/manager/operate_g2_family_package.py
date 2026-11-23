"""Perform one selected family handoff under the admitted preparation lease."""
import hashlib
import json
from pathlib import Path
import sys

import edition_delivery as builds
import edition_records as edition
import edition_review as review
import records_v2 as legacy
from source_records import ROOT, local_path
from validate_delivery import freshness


raw_binding, selection_path, work = sys.argv[1:]
binding = json.loads(raw_binding)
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

made = review.prepare_package(ROOT / manifest['path'], binding, ROOT / candidate['path'])
assert made['status'] == 'ready_for_independent_review' and made['candidate'] == candidate
package = made['record']
reopened = freshness(ROOT / manifest['path'], row['builder'], checkpoint='review_handoff',
                     record_path=ROOT / package['path'])
assert reopened['status'] == 'current' and reopened['review_state'] == 'ready_for_assigned_review'
assert reopened['candidate'] == candidate and reopened['record'] == package
ledger.unchanged()
folder = local_path(Path(scope) / 'package-checks' / f"{row['position']:02d}")
with builds._lock(folder):
    checked = builds._keep(folder / 'owner-observations.json', {
        'execution': binding['execution'], 'generation': binding['generation'],
        'task_revision': ledger.task['revision'], 'task_sha256': hashlib.sha256(ledger.raw).hexdigest(),
        'binding': binding, 'selection': selection, 'work_id': work,
        'builder': row['builder'], 'manifest': manifest, 'candidate': candidate, 'package': package,
        'prepared': made, 'original_builder_review_handoff': reopened,
    })
print(json.dumps({'work_id': work, 'package': package, 'observed': checked}))
