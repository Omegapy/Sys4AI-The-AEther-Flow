"""Reopen the exact independent carrier and retained witness for manager inspection."""

from hashlib import sha256
import json

import formal_check as formal
from task_operations import MANAGER, read, ref

RECORDS = MANAGER / 'native-proof-memory-r1697'


def load(reference):
    return json.loads(read(reference))


def raw_rows(reference):
    header, *lines = read(reference).splitlines(keepends=True)
    rows = {}
    for line in lines:
        assert len(line) <= formal.RAW_LINE_BYTES
        data = formal._declaration(json.loads(line))
        assert data['name'] not in rows
        rows[data['name']] = (data, line)
    return json.loads(header), rows


def check(native, release):
    packet = load(release['packet'])
    scope = load(release['exact_scope'])
    before = load(scope['exact_earlier_current_difference'])
    historical_header, historical_lines = raw_rows(before['historical_originating_complete_raw'])
    prior_header, prior_lines = raw_rows(before['current_independent_complete_raw'])
    current, current_header, current_rows = formal._raw_export(native['export'])
    raw_current_header, current_lines = raw_rows(current['output'])
    assert current_header == raw_current_header
    assert current['compile'] == native['compile'] and current['sources'] == [native['source']]
    assert current['profile'] == release['native_profile'] and current['qualification'] == release['native_boundary']
    assert current['imports'] == [release['operative_logic_compile']]
    assert current['owner']['binding'] == release['binding']
    assert current['request']['selected'] == native['selected_query']
    assert len(historical_lines) == before['historical_originating_row_count'] == 545
    assert len(prior_lines) == before['current_carrier_row_count'] == 514
    assert current_header['module'] == prior_header['module'] == historical_header['module']
    theorem_names = set(packet['same_proof_targets']['selected']) - set(packet['same_proof_targets']['structure_statements_only'])
    assert len(theorem_names) == 9
    historical_rows = {name: item[0] for name, item in historical_lines.items()}
    formal._compare_environment(historical_header, historical_rows, current_header, current_rows, theorem_names)
    missing = set(historical_rows) - set(current_rows)
    for name in missing:
        row = historical_rows[name]
        assert name in scope['supported_missing_helpers'] and name in current_header['missing']
        assert row['origin'] == current_header['module'] and row['kind'] in {'theorem', 'definition'} and row['body'] is not None
    assert set(current_header['missing']) == missing
    extras = set(current_rows) - set(historical_rows)
    assert extras <= {'sorryAx'} and not extras & set(current_header['owned_declarations'])
    if 'sorryAx' in extras:
        assert current_rows['sorryAx']['kind'] == 'axiom'
    assert all(current_rows[name]['kind'] == kind for name, kind in {
        f'{current_header["module"]}.Correspondence': 'inductive',
        f'{current_header["module"]}.Correspondence.mk': 'constructor',
        f'{current_header["module"]}.Correspondence.rec': 'recursor',
    }.items())

    witness = load(packet['preserved_witness'])
    assert witness['status'] == 'fresh_current_finite_witness_replayed_without_placeholder_dependencies'
    assert witness['operative_logic_compile'] == release['operative_logic_compile']
    assert witness['axioms'] == ['Quot.sound'] and len(witness['theorem_closures']) == 8
    witness_run, _, witness_rows = formal._raw_export(witness['chain']['export'])
    assert witness_run['output'] == witness['raw'] and 'sorryAx' not in witness_rows
    _, witness_lines = raw_rows(witness['raw'])
    witness_replay, _, _ = formal._execution(witness['chain']['replay'])
    assert witness_replay['compile'] == witness_run['compile'] == witness['chain']['compile']
    assert witness_replay['objects'] == witness_run['objects']
    assert witness_replay['imports'] == witness_run['imports'] == witness['chain']['imports']
    dependencies = {}
    for item in scope['witness_import_dependency_rows']:
        name = item['name']
        assert current_lines[name][1] == prior_lines[name][1] == witness_lines[name][1] == historical_lines[name][1]
        assert sha256(current_lines[name][1]).hexdigest() == item['row_sha256']
        dependencies[name] = item['row_sha256']
    assert len(dependencies) == 8
    typed = packet['same_proof_targets']
    for name, leaf_ref in typed['selected'].items():
        leaf = formal._leaf(leaf_ref, 'elaborated_type')
        row = current_rows[name]
        assert (row['type'], row['universes'], leaf['serializer']) == (leaf['expression'], leaf['universes'], typed['serializer'])
    return {
        'template': {key: native[key] for key in ('source', 'compile', 'export')},
        'current_raw': current['output'], 'current_rows': len(current_rows),
        'historical_row_count': len(historical_rows), 'current_owned': len(current_header['owned_declarations']),
        'supported_optional_missing': sorted(missing), 'additional_carrier_placeholders': sorted(extras),
        'witness': witness['chain'], 'witness_observation': packet['preserved_witness'],
        'witness_import_row_sha256s': dependencies, 'typed': typed,
        'operative_logic_compile': release['operative_logic_compile'],
    }
