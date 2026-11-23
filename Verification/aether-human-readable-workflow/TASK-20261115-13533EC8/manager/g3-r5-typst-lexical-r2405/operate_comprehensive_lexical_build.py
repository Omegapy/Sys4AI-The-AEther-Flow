"""Run the revised Comprehensive manifest beside the original native attempts."""
import argparse
import json
from pathlib import Path
import stat
import subprocess
import sys

import edition_delivery as delivery
import edition_records as edition
import records_v2 as legacy
from source_records import ROOT, admitted_scope, task_provider, task_record
from validate_delivery import freshness


def admitted(binding):
    scope = admitted_scope(binding)
    task = task_record(binding)
    state = task['orchestration']
    owner = state['assignments'][binding['assignment']]
    step = state['subtasks'][owner['subtask_id']]['baseline']['requirements'][0]
    assert step == 'PLAN-20261115-1065D00E r2 / TASK-022'
    assert owner['function'] == 'worker' and owner['native_id'] == binding['actor']
    assert owner['state'] == 'active' and owner['role_reads']
    assert binding['assignment'] == 'family-r5-affected-native-builder-01-g3' and owner['round'] == 2
    return scope, task, owner


def prepare(binding, source, selection, runtime):
    scope, _, owner = admitted(binding)
    reads = owner['fit']['reads']
    assert all(item in owner['context'] for item in (source, selection, runtime))
    source_map = edition._read_ref(selection, reads)
    work, = [row for row in source_map['rows'] if row['build_inputs'] == source]
    assert tuple(row['work_id'] for row in source_map['rows']) == tuple(legacy.FAMILY_OUTPUTS)
    authored = edition._read_ref(source, reads)
    assert authored['work_kind'] == 'manuscript' and authored['work_id'] == work['work_id']
    assert authored['logical_composition'] == work['composition']
    logical = authored['logical_composition']
    handoff = edition._record_binding(source)
    transport = scope/'manifest-inputs/notation-r2'
    parts = list(edition.iter_rows(authored['parts'], handoff, reads=reads,
                                   row_kind='part', subject=logical, required=True))
    ordered = delivery._write_table(transport/'parts', 'part', logical, parts)
    manifest = {**authored, 'schema_version':3, 'kind':'edition_manifest', 'schema':edition.schema_ref('artifact'),
                'stage_root':(scope/'stage').relative_to(ROOT).as_posix(),
                'parts':ordered, 'runtime_profile':runtime, 'owner':binding}
    selected = delivery._keep(transport/'artifact-manifest.json',edition.shape(manifest,'edition_manifest',family='artifact'))
    opened, held = edition.load_manifest(ROOT/selected['path'], binding, scope=scope, reads=reads)
    assert opened == manifest and held == scope
    return {'manifest':selected, 'source':source, 'selected_work':work['work_id'], 'part_count':len(parts)}


def complete(binding, manifest, candidate):
    scope, task, owner = admitted(binding)
    assert Path(manifest['path']) == (scope/'manifest-inputs/notation-r2/artifact-manifest.json').relative_to(ROOT)
    observed = freshness(ROOT/manifest['path'], binding, checkpoint='candidate_submission',
                         record_path=ROOT/candidate['path'])
    assert observed == {'status':'current','checkpoint':'candidate_submission','record':candidate}
    reads = owner['fit']['reads']
    current = edition.inspect_candidate(candidate, manifest, reads)
    assert current['owner'] == binding and current['work_id'] in legacy.FAMILY_OUTPUTS
    typed_subject = edition._record_binding(candidate)
    parts = list(edition.iter_rows(current['part_results'], typed_subject, reads=reads,
                                   row_kind='part_result', subject=manifest, required=True))
    assets = []
    for item in parts:
        part = edition.read_record(item['candidate'],'part_candidate',reads)
        path = ROOT/edition._checked_ref(part['pdf'],reads)
        mode = stat.S_IMODE(path.stat().st_mode)
        assert mode == 0o644 and path.stat().st_size == part['pdf_bytes']
        assets.append({'position':part['position'],'role':'part_pdf',**part['pdf'],'bytes':part['pdf_bytes'],'mode':mode})
    state = task['orchestration']
    folder = (ROOT/binding['task_path']).parent
    provider = task_provider()
    policy = provider.orch._edition_policy_ref(state,owner,ROOT,folder)
    assert policy is not None
    evidence = scope/'asset-evidence'
    table = delivery._write_table(evidence/'assets','asset',manifest,assets)
    exact = {'table':table,'subject':candidate,'owner':binding,'baseline':owner['baseline'],'round':owner['round']}
    intervals = []
    for offset in range(0,len(assets),edition.WINDOW_ITEMS):
        first,count = offset+1,min(edition.WINDOW_ITEMS,len(assets)-offset)
        receipt = delivery._keep(evidence/f'interval-{first:04d}.json',{
            **exact,'schema_version':1,'kind':'physics_edition_asset_interval','request':manifest,'first':first,'count':count})
        intervals.append({'position':len(intervals)+1,'first':first,'count':count,'receipt':receipt})
    checked = delivery._write_table(evidence/'intervals','coverage_interval',table,intervals)
    coverage = delivery._keep(evidence/'coverage.json',{
        **exact,'schema_version':2,'kind':'coverage_checkpoint','operation':'part_build',
        'next_position':len(assets)+1,'verified_intervals':checked,'previous':None,'state':'complete'})
    marker = delivery._keep(scope/'asset-sets/request-complete.json',{
        'schema_version':1,'kind':'physics_edition_asset_set','purpose':'part_build','binding':binding,
        'baseline':owner['baseline'],'round':owner['round'],'policy':policy,
        'request':manifest,'owner_record':candidate,'journal':None,'coverage':coverage})
    provider.orch.observed_changes([marker],task,state,owner,ROOT,folder)
    assert task_record(binding) == task
    return {'marker':marker,'owner_read':observed,'manifest':manifest,'candidate':candidate,'part_count':len(parts)}


def run(binding, source, selection, runtime):
    scope, task, owner = admitted(binding)
    stage = task['orchestration']['subtasks'][owner['subtask_id']]
    exact = prepare(binding, source, selection, runtime)
    manifest = exact['manifest']
    binding_json = json.dumps(binding, separators=(',', ':'))
    checks, prior, candidate = [], None, None
    for position in range(1, exact['part_count'] + 1):
        assert task_record(binding) == task
        argv = [sys.executable, '-B', str(ROOT / 'tools/physics/build.py'), 'build', manifest['path'],
                '--binding-json', binding_json, '--part-position', str(position)]
        if prior is not None:
            argv.extend(('--prior-record', prior['path']))
        completed = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True)
        observed = {'position': position, 'owner': binding, 'revision': task['revision'], 'manifest': manifest,
                    'prior_checkpoint': prior, 'exit': completed.returncode, 'stdout': completed.stdout,
                    'stderr': completed.stderr}
        try:
            status = json.loads(completed.stdout)
        except json.JSONDecodeError:
            status = None
        observed['owner_result'] = status
        directory = scope / 'notation-r2/owner-build-observations'
        if completed.returncode or not isinstance(status, dict):
            refusal = delivery._keep(directory / f'held-part-{position:04d}-r{task["revision"]}.json', observed)
            print(json.dumps({'part': position, 'held': refusal, 'owner_result': status}), flush=True)
            raise SystemExit(completed.returncode or 78)
        assert status['code'] is None and status['failure'] is None and status['part_record'] is not None
        last = position == exact['part_count']
        assert status['status'] == ('awaiting_all_page_review' if last else 'part_pending_review')
        assert status['next_position'] == (None if last else position + 1)
        assert (status['record'] is not None) is last
        selected = delivery._keep(directory / f'part-{position:04d}.json', observed)
        print(json.dumps({'part': position, 'observed': selected, 'status': status['status']}), flush=True)
        checks.append(selected)
        prior, candidate = status['checkpoint'], status['record']
    product = complete(binding, manifest, candidate)
    assert task_record(binding) == task
    owner_read = delivery._keep(scope / 'notation-r2/owner-build-observations' / 'complete.json', product)
    observed_criteria = [
        'The installed current owner reopened the exact authored work, manifest, ordered parts, input inventories and selected evidence.',
        'The fixed build CLI returned exact attributed successful native part observations. The candidate-submission owner and type checks reopen the complete qualified asset set.',
        'The completed candidate and its native evidence are private staged work. Separate layout, scientific and publication approval remain pending.',
    ]
    report = delivery._keep(scope / 'result.json', {
        'task': task['task_id'], 'assignment': binding['assignment'], 'generation': binding['generation'],
        'baseline': owner['baseline'], 'round': owner['round'], 'changes': [product['marker']],
        'checks': [owner_read, manifest, candidate, *checks],
        'criteria': [{'criterion': criterion, 'evidence': evidence} for criterion, evidence in
                     zip(stage['baseline']['criteria'], observed_criteria, strict=True)],
        'limitations': ['Private staged native build only. Independent all-page and scientific review, internal promotion and publication remain separate.'],
    })
    return {'result': report, **product}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=('prepare','complete','run'))
    parser.add_argument('binding', type=json.loads)
    parser.add_argument('references', type=json.loads, nargs='+')
    args = parser.parse_args()
    check = {'prepare': prepare, 'complete': complete, 'run': run}[args.operation]
    print(json.dumps(check(args.binding,*args.references)))
