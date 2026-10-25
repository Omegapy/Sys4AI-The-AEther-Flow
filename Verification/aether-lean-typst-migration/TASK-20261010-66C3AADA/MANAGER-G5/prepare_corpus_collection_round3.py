"""Prepare opaque candidate collection requests after actual solver completion."""
from team import *

s = state()
o = s['orchestration']
st = o['subtasks']['CORPUS-INVENTORY']
assert s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
assert st['round'] == 3 and len(st['baseline']['criteria']) == 3
assert {x['slot'] for x in st['baseline']['slots']} == {'A', 'B', 'RA', 'RB', 'SEN', 'IMPL'}
terminal_ref = ref(BASE / 'corpus-round3-solver-terminal-observation.json')
terminal = json.loads((ROOT / terminal_ref['path']).read_bytes())
receipt = terminal['receipt']
assert receipt['tool'] == 'collaboration.list_agents'
sealed_ref = ref(BASE / 'corpus-round3-sealed-candidate-receipts.json')
sealed = json.loads((ROOT / sealed_ref['path']).read_bytes())
assert sealed['round'] == 3 and sealed['baseline'] == st['digest']
assert sealed['candidate_body_access'] == 'none'
assert sealed['source'] == 'actual final native owner messages and observed tool terminals'
assert set(sealed['candidates']) == {'A', 'B'}


def keep(name, value):
    path = BASE / name
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(path)


prepared = []
for letter in ('A', 'B'):
    aid = 'G5-CORPUS-' + letter
    a = o['assignments'][aid]
    assert a['state'] == 'active' and a['baseline'] == st['digest'] and a['round'] == 3
    assert a['native_id'] == '/root/migration_manager_g5/corpus_' + letter.lower()
    row = next(x for x in receipt['result']['agents'] if x['agent_name'] == a['native_id'])
    status = row['agent_status']
    assert status == 'completed' or isinstance(status, dict) and set(status) == {'completed'}
    metadata = sealed['candidates'][letter]
    assert metadata['native_id'] == a['native_id'] and metadata['owned_writes_stopped'] is True
    assert metadata['live_handles'] == []
    assert metadata['final_writer']['exit_code'] == 0 and metadata['final_writer']['chunk_id']
    assert metadata['final_writer'].get('session_id') is None
    candidate = metadata['candidate']
    assert ref(candidate['path']) == candidate
    source = ROOT / candidate['path']
    assert source.stat().st_size <= 250000
    assert any(candidate['path'].startswith(p.rstrip('/') + '/') for p in a['fit']['writes'])
    # Exact candidate bytes are hashed and copied by the public owner only.
    # Do not deserialize either body before the current visibility gates.
    previous = [c for c in o['candidates'].values()
                if o['assignments'][c['assignment_id']]['subtask_id'] == 'CORPUS-INVENTORY'
                and o['assignments'][c['assignment_id']]['slot'] == letter]
    leaves = [c for c in previous
              if not any(n['supersedes'] == c['candidate_id'] for n in previous)]
    assert len(leaves) == 1
    prior = leaves[0]
    assert prior['round'] == 2
    artifact_id = aid + '-R3-CANDIDATE'
    candidate_id = 'G5-CANDIDATE-CORPUS-' + letter + '-R3'
    assert artifact_id not in o['artifacts'] and candidate_id not in o['candidates']
    steps = [
        ('stop-' + letter, 'assignment.observe',
         {'assignment_id': aid, 'receipt': receipt,
          'changes': [candidate, terminal_ref, sealed_ref]}),
        ('artifact-' + letter, 'artifact.register',
         {'artifact_id': artifact_id, 'assignment_id': aid, 'source_path': candidate['path']}),
        ('candidate-' + letter, 'candidate.record',
         {'candidate_id': candidate_id, 'assignment_id': aid, 'artifact_id': artifact_id,
          'baseline': st['digest'], 'round': 3, 'supersedes': prior['candidate_id'],
          'findings': None,
          'revalidation': (
              'Current round3 evidence applicability successor under exact common packet '
              'ba3ef80e3299c0473ac6ac97a5052b17e158c25ee724ef55d64f0690c6e37bc1. '
              'Preserve originating candidate ' + prior['candidate_id'] + ' and its full history. '
              'Actual stopped owner returns ' + candidate['path'] + ' SHA256 ' + candidate['sha256'] +
              '; immutable metadata ' + sealed_ref['path'] + ' SHA256 ' + sealed_ref['sha256'] +
              '. Opaque registration establishes current identity only; complete semantic review, '
              'mapped current pass, senior synthesis, acceptance and separate map implementation remain pending.')})
    ]
    for label, kind, data in steps:
        prepared.append(keep('corpus-round3-' + label + '-request.json', {
            'label': 'round3-' + label, 'kind': kind, 'data': data,
            'summary': kind + ' for the exact stopped original014 round3 solver ' + letter + '.',
            'evidence': [
                'Both original solvers were dispatched under identical current inputs before any candidate import.',
                'Actual completed native receipts, final writer terminals, no-live-handle reports and exact owned candidate path/hash/size checked without deserializing proposal bodies.',
                'Current successor preserves the original candidate chain and explicit revalidation. Scientific coverage and review outcomes are not inferred from native completion or identity.'
            ],
            'current_summary': 'Original014 round3 retains the complete six-function team, all three criteria, all nine papers and all33requirements/34units. Historical solver-B and reviewer-RB incidents remain attributable. Current candidate identity is not semantic acceptance; current mapped first assessments, final reviews, senior and separate implementation remain.',
            'next_step': 'Apply only uncommitted requests serially through the public owner with observed terminal returns. Complete current canonical set, then both same mapped reviewer continuations before opening candidate bodies.'
        }))
assert state()['revision'] == s['revision']
print(json.dumps({'requests': prepared, 'expected_start_revision': s['revision'],
                  'baseline': st['digest'], 'canonical_mutations': 0,
                  'native_wakes': 0, 'candidate_bodies_deserialized': 0}), flush=True)
