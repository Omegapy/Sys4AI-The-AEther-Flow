"""Reopen the exact controlled two-part evidence with the installed TASK-009 owner."""
import json
from pathlib import Path
import sys
from unittest.mock import patch

ROOT = Path.cwd()
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'tools/physics'))
import edition_records as records
import edition_review as review
import native_pdf
import run_confined
from source_records import load_json, reference


def reject_launch(*args, **kwargs):
    raise AssertionError('This controlled readback grants no native launch.')


def main():
    adoption = load_json(HERE / 'adoption-readback.json')
    assert adoption['state'] == 'installed_read_back'
    for item in adoption['changes']:
        reference(item)
    approval = load_json(reference(adoption['approval']))
    dependency = approval['frozen_adopted_dependency']
    report = load_json(reference(dependency))
    readback_ref, = [row for row in report['checks'] if Path(row['path']).name == 'native-readback.json']
    presented = load_json(reference(readback_ref))
    manifest, candidate = presented['manifest'], presented['candidate']
    ledger = review._Ledger(adoption['binding'])
    verification = ledger.state('verified_current', 'QUALIFIED-PART-EXERCISE', ledger.task, ROOT, ledger.folder)
    observed = []
    with (
        patch.object(run_confined.NativeSession, 'run', side_effect=reject_launch),
        patch.object(native_pdf.PDFSession, 'run', side_effect=reject_launch),
    ):
        declared, built = review._inspect_build(ledger, manifest, candidate)
        for row in review._parts(candidate, built, ledger.reads):
            item = row['candidate']
            part = records.read_record(item, 'part_candidate', ledger.reads)
            intervals = records.iter_rows(part['page_index'], records._record_binding(item),
                                          reads=ledger.reads, row_kind='coverage_interval',
                                          subject=part['declaration'], required=True)
            for interval in intervals:
                seen = review._range(ledger, item, part, interval)
                observed.append({'part': part['part_id'], 'pdf': part['pdf'], **seen})
    ledger.unchanged()
    assert len(observed) == 4 and sum(len(row['pages']) for row in observed) == 6
    output = {'status': 'current_controlled_candidate_and_ranges', 'task_revision': ledger.task['revision'],
              'qualified_result_id': verification['result_id'], 'manifest': manifest, 'candidate': candidate,
              'builder': built['owner'], 'runtime': declared['runtime_profile'], 'ranges': observed,
              'native_processes_launched': 0, 'scope': 'installed build and ordered range owner readback'}
    print(json.dumps(output, ensure_ascii=False, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
