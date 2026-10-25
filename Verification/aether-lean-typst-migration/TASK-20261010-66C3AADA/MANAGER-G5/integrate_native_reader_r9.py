"""Serial ordinary Task integration after actual stopped-owner inspection."""
from team import *

def keep(name, value):
    path = BASE / name
    with path.open('x') as handle:
        json.dump(value, handle, indent=2)
        handle.write('\n')
    return ref(path)

if __name__ == '__main__':
    assert state()['revision'] == 891
    q = ROOT / ('Verification/aether-lean-typst-migration/' + TASK + '/work/G5-NATIVE/reader-adoption-r9')
    result = json.loads((q / 'result.json').read_bytes())
    assert ref(q / 'result.json')['sha256'] == 'df4c857df2ebc652cfdacd688ccffa7e366671ee63ea02d84e3efaf56a6e9d93'
    inspection = ref(BASE / 'native-reader-r9-manager-inspection.json')
    assert inspection['sha256'] == '956b823b9c53cdd4c0ee21cbafcc259b5b563e016de99dcb3ea3220543b52ba7'
    terminal = json.loads((BASE / 'native-reader-r9-terminal-observation.json').read_bytes())
    assert terminal['actual_native_completed']
    snapshot = ref(BASE / 'boards/NATIVE-TRUST/collaboration/snapshots/native_reader_r9_final.json')
    pages = json.loads((BASE / 'native-reader-r9-manager-final-digest.json').read_bytes())
    items = [item for page in pages for item in page['items']]
    assert pages[-1]['remaining'] == 0 and len(items) == 31
    for item in items:
        assert ref(item['source']['path']) == item['source']
    checks = [inspection, result['adoption'], *result['command_captures'], *result['checks'].values(), result['preservation'], snapshot]
    limits = [
        'Seven installed fixture tests retain explicitly synthetic descriptors; genuine retained qualification and real raw checks are separate.',
        'No native compilation, export, replay, PDF or new qualification occurred. All 20 existing native profiles and scientific sources remain preserved.',
        'Current old environments reject their changed adapter reference. Proper originating environment, target, approval, original proof team, pilot and corpus-link refresh remain required.',
        'Raw repeated-read measurements and complete Python process duration are distinct; no full promotion/freshness speedup or scientific acceptance is claimed.',
    ]
    criteria = [dict(criterion=row['requirement'], evidence=row['observation'] +
        ' Manager inspected the complete exact handoff, code and actual observations, independently rehashed 133 references, observed the same native owner completed and recorded every current material target. Earlier native/scientific records retain their original attribution; downstream current acceptance is separate.') for row in result['criteria']]
    events = [
        ('observe-r9', 'assignment.observe', dict(assignment_id='G5-NATIVE', receipt=terminal['receipt'], changes=[*result['changes'], ref(q / 'result-leaf.json')])),
        ('artifact-r9', 'artifact.register', dict(artifact_id='G5-NATIVE-R9-RESULT', assignment_id='G5-NATIVE', source_path=str((q / 'result-leaf.json').relative_to(ROOT)))),
        ('snapshot-r9', 'artifact.register', dict(artifact_id='G5-NATIVE-R9-REVIEW-SNAPSHOT', assignment_id='MANAGER-G5', source_path=snapshot['path'])),
        ('result-r9', 'result.record', dict(result_id='G5-RESULT-NATIVE-R9', assignment_id='G5-NATIVE', acceptance_id=None,
            baseline=result['baseline']['sha256'], round=9, artifact_ids=['G5-NATIVE-R9-RESULT'], changes=result['changes'], checks=checks, limitations=limits)),
        ('verify-r9', 'subtask.verify', dict(subtask_id='NATIVE-TRUST', baseline=result['baseline']['sha256'], round=9,
            result_id='G5-RESULT-NATIVE-R9', acceptance_id=None, artifacts=['G5-NATIVE-R9-RESULT', 'G5-NATIVE-R9-REVIEW-SNAPSHOT'],
            criteria=criteria, inspection=[inspection, snapshot])),
    ]
    for label, kind, data in events:
        request = keep('native-reader-r9-' + label + '-request.json', dict(label=label, kind=kind, data=data,
            summary='Record actual stopped Native reader adoption and current engineering evidence through the original owner.',
            evidence=[inspection['path'] + ' SHA256 ' + inspection['sha256'],
                      'Exact two-file adoption, seven installed focused tests, genuine retained qualification and positive/negative raw checks; all six original engineering criteria retained.'],
            next_step='Complete affected original target, delivery, proof-team, pilot and corpus reference refresh before freezing Foundations inputs.'))
        outcome = subprocess.run([PYTHON, '-B', '-u', str(BASE / 'native_reader_event.py'), request['path']], capture_output=True, text=True)
        print(outcome.stdout, outcome.stderr, flush=True)
        assert outcome.returncode == 0, (outcome.stdout, outcome.stderr)
    rows = []
    for item in items:
        for target in item['message']['targets'] or [None]:
            rows.append(dict(message_id=item['message']['message_id'], target=target, disposition='addressed', owner='MANAGER-G5',
                decision_kind='verification', decision_id='NATIVE-TRUST', evidence=[inspection, snapshot],
                reason='Current round 9 engineering verification retains the exact prior source-finding dispositions and original host-evidence limits. The reviewed reader change preserves those predicates; actual installed and genuine retained-data checks support its affected scope. New adoption notice is resolved at engineering level. Whole-adapter refusal and all originating downstream current-owner gates remain mandatory.'))
    assessed = collab('G5-POLICY-NATIVE-TRUST', 'assess', dict(subtask='NATIVE-TRUST', assessments=rows))
    assessment = keep('native-reader-r9-manager-assessment.json', assessed)
    assert assessed['eligible'] and not assessed['pending']
    print(json.dumps({'revision': state()['revision'], 'verification': 'G5-RESULT-NATIVE-R9',
                      'assessment': assessment, 'messages': len(items), 'targets': len(rows)}), flush=True)
