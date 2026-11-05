"""One fresh missing-only RA reservation, then the first B reservation only if RA succeeds; no retry loop."""
from team import *
import datetime
import time

assert state()['revision'] == 1385
assert ref(TASKDIR / 'task.json')['sha256'] == '511a9dd57d1c72185345f8599f47296502c95168880c5a415e23fe17c3ead52f'
assert ref(BASE / 'foundations-round3-registration-complete-terminal.json')['sha256'] == '073313b8a2e0840d32078cce6e14841bb475a949a8fa7f2ac1ffac1ebcdc8383'
for letter, expected in [('A','3d27d39eb821dc4b57cc72c498c6a0a32179053357ffa0b981d2fb172493d2dc'),
                         ('B','c00559f737745668e67068f0a1e8cb50f5c29e7faa5dd031df1b05b75a3a477a')]:
    path = BASE / ('foundations-R' + letter + '-round3-reservation-prepared-refresh.json')
    assert ref(path)['sha256'] == expected
    prepared = json.loads(path.read_bytes())
    data = prepared['data']; aid = data['assignment_id']
    assert prepared['kind'] == 'assignment.reserve' and aid == 'G5-FOUNDATIONS-R' + letter
    s = state(); assert aid not in s['orchestration']['assignments']
    assert data['settings'] == s['orchestration']['settings']
    for binding in data['context'] + data['runtime']['evidence']:
        assert ref(binding['path']) == binding
    roster = json.loads((BASE / 'foundations-reviewers-round3-refreshed-native-roster.json').read_bytes())
    assert 0 <= (datetime.datetime.now(datetime.timezone.utc)-datetime.datetime.fromisoformat(roster['observed_at'])).total_seconds() <= 180
    spec = {'label': 'foundations-R' + letter + '-round3-reserve-current01', 'kind': 'assignment.reserve', 'data': data,
            'summary': 'Reserve the original distinct mapped Foundations ' + letter + ' reviewer after the complete sealed candidate set.',
            'evidence': [ref(path)['path'] + ' SHA256 ' + expected,
                         'Both original solver returns and six serial collection events are actual and terminal; candidate bodies remain sealed through both full-history reviewer launches.'],
            'current_summary': 'Original015 full63selected/41home-owner/21open-obligation review is entering its two assigned independent reviews. All three criteria, six functions and later33requirements/34units/ninepapers remain.',
            'next_step': 'Launch each reserved reviewer once with exact inherited settings; record actual receipt before required reads/current admission/checkpoints and new substantive release.'}
    request = BASE / ('foundations-R' + letter + '-round3-reserve-current01-request.json')
    with request.open('x') as stream:
        json.dump(spec,stream,indent=2);stream.write('\n')
    started=time.monotonic()
    run=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(request.relative_to(ROOT))],capture_output=True,text=True)
    outer=BASE/('foundations-R'+letter+'-round3-reserve-current01-outer-return.json')
    with outer.open('x') as stream:
        json.dump({'argv':run.args,'returncode':run.returncode,'seconds':time.monotonic()-started,'stdout':run.stdout,'stderr':run.stderr},stream,indent=2);stream.write('\n')
    print(json.dumps({'assignment':aid,'returncode':run.returncode,'revision':state()['revision'],'outer':ref(outer)}),flush=True)
    assert run.returncode==0 and state()['revision']==s['revision']+1
print(json.dumps({'status':'both_original_reviewers_reserved_no_launch','revision':state()['revision']}),flush=True)
