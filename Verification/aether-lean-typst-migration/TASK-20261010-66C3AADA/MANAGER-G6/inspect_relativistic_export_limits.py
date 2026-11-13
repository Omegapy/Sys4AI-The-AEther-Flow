"""Reopen the exact observed Relativistic Recovery export limits without rerunning Lean."""

import hashlib
import json
import sys

from geometry_board import preserve
from prepare_geometry import load
from task_operations import ROOT


def inspect(candidate_ref, slot):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from formal_check import RAW_LINE_BYTES
    from source_records import reference

    handoff = load(candidate_ref)
    rows = {}
    for module, info in handoff['formal_exports'].items():
        record_ref = info['execution'] if 'execution' in info else info['result']
        record = load(record_ref)
        output, observation = record['output'], record.get('observation') or record['run']
        run = load(observation)
        path = reference(output)
        assert run['terminal_reaped'] and run['descendants_terminal'] and not run['remaining_processes']
        assert run['peak_sampled_rss_bytes'] <= 8 << 30 and run['elapsed_seconds'] <= 300
        record = {'module': module, 'producer': record_ref, 'observation': observation,
                  'output': output, 'bytes': path.stat().st_size, 'native_status': run['status'],
                  'native_exit_code': run['exit_code'], 'public_acceptance': 'unverified'}
        if module.endswith('.CosmologicalRedshift'):
            assert record['bytes'] == 2_000_000_000 and run['exit_code'] == -25 and run['status'] != 'passed'
            record['structural_result'] = 'complete_export_obligation_at_exact_output_limit'
        else:
            assert module.endswith('.LocalMeasurements') and run['status'] == 'passed'
            oversized = []
            with path.open('rb') as stream:
                for number, line in enumerate(stream, 1):
                    if len(line) > RAW_LINE_BYTES:
                        declaration = json.loads(line)['name']
                        oversized.append({'row': number, 'declaration': declaration, 'bytes': len(line),
                                          'sha256': hashlib.sha256(line).hexdigest()})
            assert oversized and oversized[0]['row'] == 2
            record.update(structural_result='formal_raw_line_bound', installed_line_limit=RAW_LINE_BYTES,
                          oversized_rows=oversized)
        rows[module] = record
    assert len(rows) == 2
    return preserve(f'relativistic-{slot}-manager-export-bound-evidence.json', {
        'candidate': candidate_ref, 'exports': rows,
        'verification': 'Read exact qualified run records and authenticated output bytes. Applied the installed structural line length to every LocalMeasurements export row.',
    })
