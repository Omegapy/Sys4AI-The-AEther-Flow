"""Reopen the round 5 controlled candidate and its admitted page windows."""

import json
import sys
from types import SimpleNamespace
from unittest.mock import patch

import edition_records as records
import edition_review as review
import native_pdf
import run_confined
from source_records import ROOT, load_json, reference, task_record
from validate_delivery import freshness


def refuse_launch(*args, **kwargs):
    raise RuntimeError('Native launch is outside this readback.')


def main(control_ref):
    control = load_json(reference(control_ref))
    expected = control['exact_current_candidate']
    candidate_ref = expected['record']
    builder = control['builder']
    binding = {
        **builder,
        'assignment': 'edition-continuation-successor-check',
        'actor': '/root/human_readable_manager_g2/edition_continuation_successor_check',
    }
    task = task_record(binding)
    assignment = task['orchestration']['assignments'][binding['assignment']]
    records.require(
        assignment['state'] == 'active'
        and assignment['round'] == 5
        and assignment['baseline'] == '46e0251aadb6b4aaec32ad7316b686a3f1a92d8a2d6be8081503243651114ae6'
        and control_ref in assignment['context']
        and assignment['native_id'] != builder['actor'],
        'unexpected_current_check_binding',
    )
    reads = assignment['fit']['reads']
    candidate = records.read_record(candidate_ref, 'edition_candidate', reads)
    manifest_ref = candidate['manifest']
    manifest = records.read_record(manifest_ref, 'edition_manifest', reads, family='artifact')
    records.require(candidate['owner'] == manifest['owner'] == builder, 'controlled_builder_binding')

    with (
        patch.object(run_confined.NativeSession, 'run', side_effect=refuse_launch),
        patch.object(native_pdf.PDFSession, 'run', side_effect=refuse_launch),
    ):
        selection = freshness(
            ROOT / manifest_ref['path'],
            builder,
            checkpoint='candidate_submission',
            record_path=ROOT / candidate_ref['path'],
        )
        if selection != expected:
            print(json.dumps({'expected': expected, 'selection': selection}, indent=2))
            return 78
        parts = []
        for row, bound in zip(
            review._parts(candidate_ref, candidate, reads), control['checked_parts'], strict=True,
        ):
            records.require(row == bound['part'], 'controlled_part_selection')
            part_ref = row['candidate']
            part = records.read_record(part_ref, 'part_candidate', reads)
            for field in ('pdf', 'compile_run', 'label_query_run', 'accounting'):
                records.require(part[field] == bound[field], 'controlled_part_' + field)
                reference(part[field], reads)
            records.require(part['page_count'] == bound['pages'] == 3, 'controlled_part_page_count')
            intervals = records.iter_rows(
                part['page_index'], records._record_binding(part_ref), reads=reads,
                row_kind='coverage_interval', subject=part['declaration'], required=True,
            )
            ranges = []
            for interval, bound_interval in zip(intervals, bound['ranges'], strict=True):
                records.require(interval == bound_interval, 'controlled_range_selection')
                opened = review._range(SimpleNamespace(reads=reads), part_ref, part, interval)
                pages = list(range(interval['first'], interval['first'] + interval['count']))
                records.require([entry['page'] for entry in opened['pages']] == pages, 'controlled_range_order')
                ranges.append({**interval, **opened})
            records.require(
                [page['page'] for interval in ranges for page in interval['pages']] == [1, 2, 3],
                'controlled_part_page_coverage',
            )
            parts.append({
                'position': row['position'], 'part_id': row['part_id'], 'candidate': part_ref,
                'page_index': part['page_index'], 'page_count': part['page_count'],
                **{field: part[field] for field in ('pdf', 'compile_run', 'label_query_run', 'accounting')},
                'ranges': ranges,
            })
    records.require([part['position'] for part in parts] == [1, 2], 'controlled_part_order')
    records.require(sum(len(part['ranges']) for part in parts) == 4, 'controlled_range_count')
    records.require(task_record(binding)['revision'] == task['revision'],
                    'controlled_task_changed')
    print(json.dumps({
        'source': control_ref, 'task_revision': task['revision'], 'builder': builder,
        'selection': selection, 'manifest': manifest_ref, 'ordered_part_results': candidate['part_results'],
        'parts': parts, 'range_count': 4, 'page_count': sum(part['page_count'] for part in parts),
        'native_processes_launched': 0,
    }, indent=2, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main({'path': sys.argv[1], 'sha256': sys.argv[2]}))
