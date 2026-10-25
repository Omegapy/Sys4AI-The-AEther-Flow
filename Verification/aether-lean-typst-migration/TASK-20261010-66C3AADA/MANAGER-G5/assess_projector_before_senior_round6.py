from team import *

assert state()['revision'] == 952
name = 'projector_senior_r6_manager'
digest = collab('G5-POLICY-PROJECTOR', 'digest', extra=('--items', '20'))
out = BASE / 'projector-senior-r6-manager-digest.json'
with out.open('x') as stream:
    json.dump(digest, stream, indent=2)
    stream.write('\n')
assert digest['remaining'] == 0
rows = []
ids = []
for item in digest['items']:
    message = item['message']
    ids.append(message['message_id'])
    assert message['message_id'] == 'MANAGER-G5.projector_r4_timing_disposition'
    if not message['material']:
        continue
    for target in message['targets']:
        letter = 'A' if 'G5-PROJECTOR-A-R4-CANDIDATE' in target['path'] else 'B'
        assert 'G5-PROJECTOR-' + letter + '-R4-CANDIDATE' in target['path']
        rows.append({'message_id': message['message_id'], 'target': target, 'disposition': 'addressed',
                     'owner': 'MANAGER-G5', 'decision_kind': 'review',
                     'decision_id': 'G5-REVIEW-PROJECTOR-' + letter + '-R6',
                     'evidence': [ref(str((BASE / 'projector-reviews-manager-inspection-round6.json').relative_to(ROOT))),
                                  ref(str((BASE / 'projector-r6-first-assessment-barrier.json').relative_to(ROOT)))],
                     'reason': 'Historical Director early R4 candidate view and actual no-scientific-relay disposition remain preserved, not erased. Both genuine current mapped reviews preserve their own first assessments and unchanged mathematical source. Current manager/Director body inspection followed the complete candidate set and both actual mapped continuations; substantive conclusions were held until both current first assessments. The same senior receives exact timing/history. No new initial independent pass or success of an old unpublished participant receipt is claimed.'})

def exact_payload_call(command, filename, payload):
    p = BASE / filename
    with p.open('x') as stream:
        json.dump(payload, stream, indent=2)
        stream.write('\n')
    return collab('G5-POLICY-PROJECTOR', command, extra=('--payload-file', str(p.relative_to(ROOT))))

assessment = exact_payload_call('assess', 'projector-senior-r6-manager-assessment-payload.json', {'subtask': 'PROJECTOR', 'assessments': rows})
out = BASE / 'projector-senior-r6-manager-assessment.json'
with out.open('x') as stream:
    json.dump(assessment, stream, indent=2)
    stream.write('\n')
assert assessment['eligible'] and not assessment['pending']
snapshot = exact_payload_call('snapshot', 'projector-senior-r6-manager-snapshot-payload.json', {'operation_id': name, 'selected_ids': ids, 'assessments': rows})
receipt = BASE / 'projector-senior-r6-manager-snapshot-receipt.json'
with receipt.open('x') as stream:
    json.dump(snapshot, stream, indent=2)
    stream.write('\n')
print(json.dumps({'assessment': ref(str(out.relative_to(ROOT))), 'snapshot_receipt': ref(str(receipt.relative_to(ROOT))), 'snapshot': ref(str((BASE / ('boards/PROJECTOR/collaboration/snapshots/' + name + '.json')).relative_to(ROOT))), 'messages': len(ids), 'targets': len(rows)}))
