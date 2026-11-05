"""Finite inspection of the actual stopped R9 mapped returns; no producer calls."""
from team import *
import datetime

W = TASKDIR / 'artifacts/orchestration/work'
TASKSHA = '36eff96fa2c3602d3080272504368258a2a73c36da0ac47bc60bd544322e64c4'

def keep(name, value):
    p = BASE / name
    with p.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(p)

def load(reference):
    assert ref(reference['path']) == reference, reference
    return json.loads((ROOT / reference['path']).read_bytes())

def references(value):
    if isinstance(value, dict):
        if isinstance(value.get('path'), str) and isinstance(value.get('sha256'), str):
            yield {key: value[key] for key in ('path', 'sha256')}
        for child in value.values():
            yield from references(child)
    elif isinstance(value, list):
        for child in value:
            yield from references(child)

def main():
    s = state(); o = s['orchestration']; st = o['subtasks']['PROJECTOR']
    assert s['revision'] == 1500 and ref(TASKDIR / 'task.json')['sha256'] == TASKSHA
    assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5 and o['stage'] == 'active'
    assert st['round'] == 9 and len(st['baseline']['criteria']) == 3
    obsref = ref(BASE / 'projector-reader-r9-reviewer-terminal-observations.json'); obs = load(obsref)
    assert obsref['sha256'] == '40359e716df3351f39685cbd7be3ef9f63754c9903b11c7b028fee71ee828c8e'
    barrierref = ref(BASE / 'projector-reader-r9-first-assessment-barrier.json'); barrier = load(barrierref)
    assert barrierref['sha256'] == 'ce6399eff084abb4066016cb93c20024d0d185346f2f4d11336a9138a403aa66'
    comparisonref = ref(BASE / 'projector-reader-r9-private-candidate-inspection.json'); comparison = load(comparisonref)
    assert comparisonref['sha256'] == '255ae0bfc52476be88eddaff3aef10712bb348d1c6615db4b5d4bbafe34b4f6c'
    packetref = ref(BASE / 'inputs-G5-PROJECTOR-round9.json'); packet = load(packetref)
    historical = [packet['observed_task'], packet['observed_plan']]
    output = {}
    for tag in ('RA', 'RB'):
        aid = 'G5-PROJECTOR-' + tag; a = o['assignments'][aid]; letter = tag[-1]
        actual = obs['owners'][tag]; rr = actual['review']; r = load(rr); extra = []
        assert actual['review_bytes'] == (ROOT / rr['path']).stat().st_size <= 250000
        assert actual['final_writer']['exit_code'] == 0 and actual['active_handles'] == [] and actual['writes_stopped']
        assert next(row for row in obs['agents'] if row['agent_name'] == a['native_id'])['agent_status'] == 'completed'
        assert a['state'] == 'active' and a['round'] == r['round'] == 9 and a['baseline'] == r['baseline']['sha256'] == st['digest']
        assert r['candidate'] == comparison['candidates'][letter]['candidate']
        assert r['candidate_id'] == 'G5-CANDIDATE-PROJECTOR-' + letter + '-R9' and r['outcome'] == 'pass'
        assert not r.get('mandatory_findings', r.get('mandatory_revisions'))
        assert r['first_assessment'] == barrier['assessments'][aid]['first_assessment']; load(r['first_assessment'])
        contract = load(r['contract']); extra.append(contract)
        assert r['contract'] in a['context'] and contract['criteria'] == st['baseline']['criteria']
        if tag == 'RA':
            assert [row['criterion'] for row in r['criteria']] == [1, 2, 3]
            criteria = [dict(criterion=text, returned_criterion_number=index+1, assessment=row)
                        for index, (text, row) in enumerate(zip(contract['criteria'], r['criteria']))]
            rd = r['own_delivery']; ar = rd['accepted_record']; accepted = load(ar)
            cr = load(rd['build'])['result']['record']; pages = rd['pages']; source = rd['editable_typst']
            freshnessref = rd['final_freshness']; auditref = r['operational_evidence']['audit']
            priorref = r['preservation']['inventory']; prior = load(priorref); priorrefs = prior['files']
            assert prior['count'] == len(priorrefs) == r['preservation']['prior_own_files_unchanged'] == 326
            assert r['operational_evidence']['construction_provenance'] == {'observed_task': historical[0], 'observed_plan': historical[1]}
            termref = r['operation_terminals']; terms = load(termref)
            assert all(row['exit_code'] == 0 for row in terms['actual_operations'])
            assert not terms['owned_helper_running'] and not terms['native_processes_running']
            writerref = ref(W / aid / 'round9/final-writer-receipt.json'); writer = load(writerref)
            assert writer['actual_writer'] == {'chunk_id': '589a83', 'exit_code': 0} and writer['review'] == rr
            assert writer['owned_handles'] == [] and not writer['owned_helpers_running'] and not writer['native_processes_running']
            extra += [writer, writerref]
            checkpoints = r['collaboration']['checkpoints']
        else:
            assert [row['criterion'] for row in r['criteria']] == st['baseline']['criteria']; criteria = r['criteria']
            rd = r['review_draft']; ar = rd['accepted_record']; accepted = load(ar)
            cr = rd['candidate_build']; pages = rd['page_previews']; source = rd['typst']
            freshnessref = rd['final_checks']; auditref = r['operational_audit']['report']
            priorref = r['history']['prior_namespace_baseline']; prior = load(priorref); priorrefs = prior
            assert len(priorrefs) == r['history']['preservation']['prior_files'] == 712
            termref = r['handoff']['actual_terminals']; terms = load(termref)
            assert terms['active_handles'] == [] and terms['all_prior_helpers_terminal']
            for row in terms['terminal_receipts'].values():
                receipt = load(row['receipt']); extra.append(receipt)
                last = receipt['observations'][-1]
                assert last['exit_code'] == row['exit_code'] == 0 and last['chunk_id'] == row['final_chunk'] and 'session_id' not in last
            checkpoints = r['collaboration']['four_actual_checkpoints']
        candidate = load(cr); layout = load(rd['layout_review']); pointer = load(rd['current_pointer'])
        assert pointer['record'] == ar and pointer['state'] == 'current' and pointer['latest_failure'] is None
        assert accepted['state'] == 'accepted' and candidate['state'] == 'pending_review'
        assert accepted['candidate'] == cr and accepted['layout_review'] == rd['layout_review'] and layout['candidate'] == cr
        assert {key for key in candidate if candidate[key] != accepted[key]} == {'state', 'candidate', 'layout_review'}
        assert len(accepted['documents']) == 1; doc = accepted['documents'][0]
        detail = load(doc['detail']); inspection = load(detail['inspection']); manifest = load(rd['manifest'])
        assert len(pages) == doc['page_count'] == detail['page_count'] == inspection['page_count'] == 4
        assert doc['page_previews'] == detail['page_previews'] == pages and doc['outputs'] == detail['outputs'] == [rd['pdf']]
        assert inspection['pdf_sha256'] == rd['pdf']['sha256']
        assert inspection['metadata']['author'] == inspection['metadata']['creationDate'] == ''
        assert detail['document_contract'] == manifest['documents'][0] and detail['document_contract']['channel'] == 'research_draft'
        assert detail['elapsed_milliseconds'] < 300000
        fresh = load(freshnessref); audit = load(auditref)
        assert fresh['freshness']['status'] == 'current' and fresh['freshness']['record'] == ar
        assert fresh.get('native_calls', fresh.get('native_calls_during_final_read')) == 0
        assert fresh.get('process_entry_attempts', fresh.get('entry_attempts')) == []
        assert audit['status'] == 'passed' and audit['native_calls'] == 0 and audit['native_entry_attempts'] == []
        assert audit['protected_reference_count'] == 244
        native = []
        for key in ('compile_run', 'query_run', 'pdf_run'):
            n = load(detail[key]); extra.append(n)
            assert n['status'] == 'passed' and n['exit_code'] == 0 and n['terminal_reaped'] and n['descendants_terminal']
            assert not n['descendant_inventory_unknown'] and not n['remaining_processes'] and not n['errors'] and n['stop_reason'] is None
            assert hashlib.sha256(n['policy'].encode()).hexdigest() == n['policy_sha256']
            native.append(dict(operation=key, reference=detail[key], exit_code=0, elapsed_seconds=n['elapsed_seconds']))
        checkpoint_summary = []
        assert len(checkpoints) == 4
        for checkpoint in checkpoints:
            ck = load(checkpoint); extra.append(ck)
            if tag == 'RB': assert ck['children_all_waited']
            checkpoint_rows = ck['results'] if 'results' in ck else ck['digest_pages'] + [ck['pending']]
            for row in checkpoint_rows:
                reference = row if tag == 'RA' else row['reference']; child = load(reference); extra.append(child)
                assert child['exit_code'] == 0
                if tag == 'RA': assert child['child_terminal_reaped']
                else: assert ck['children_all_waited']
                result = json.loads(child['stdout'])
                if tag == 'RB': assert result == row['result']
                assert not result.get('items', result.get('requests', [])) and result.get('remaining', 0) == 0
                checkpoint_summary.append(dict(reference=reference, exit_code=0, empty=True))
        extra += [accepted, candidate, layout, pointer, detail, inspection, manifest, fresh, audit, prior, terms]
        selected = list(references(r)) + [rr, obsref, barrierref, comparisonref, packetref, priorref, termref]
        selected += [item for value in extra for item in references(value)]
        unique = {(v['path'], v['sha256']): v for v in selected}
        rows = []; dispositions = []
        for v in unique.values():
            if v in historical:
                dispositions.append(dict(reference=v, parent=packetref, scope='Exact explicitly labelled packet-construction provenance; not a current lease or operative dependency.'))
                continue
            p = ROOT / v['path']; size = p.stat().st_size; digest = hashlib.sha256()
            with p.open('rb') as stream:
                while block := stream.read(1024 * 1024): digest.update(block)
            assert digest.hexdigest() == v['sha256'], v
            rows.append(dict(v, bytes=size))
        inventory = keep('projector-' + tag + '-reader-r9-final-reference-inventory.json',
                         dict(references=rows, count=len(rows), bytes=sum(v['bytes'] for v in rows), mismatches=[], historical_provenance_dispositions=dispositions))
        assert ref(TASKDIR / 'task.json')['sha256'] == TASKSHA
        result = dict(status='passed', round=9, baseline=st['digest'], task_revision=1500, task_sha256=TASKSHA,
                      review=rr, review_bytes=actual['review_bytes'], criteria=criteria, mandatory_findings=[],
                      final_writer=actual['final_writer'], terminal_observation=obsref, first_assessment_barrier=barrierref,
                      reference_inventory=inventory, reference_count=len(rows), prior_files_preserved=len(priorrefs),
                      pure_audit=auditref, current_draft=ar, freshness=freshnessref, all_four_pages_directly_viewed=pages,
                      source=source, native_records=native, checkpoints=checkpoint_summary,
                      findings='Exact ordered algebra, model scope and full required causal procedure remain supported at mapped proposal level. Every current review page is readable; sparse continuation pages are not a mandatory defect. No integrated acceptance inferred.',
                      reading_attribution='Full RB semantic projection6da79f and source05a2ea; RA projection291327 recovered omitted middle fields and full source in fd77e8. Actual terminal schemas recovered12e9bf/05a2ea. Display520283 mistakenly printed a prior inventory list before a read-only AttributeError; bounded schema recovery supplies the used fields, no omitted historical body reading claimed. All eight review PNGs viewed directly. Reference inventories are exact-byte checks, not new semantic or public/native validation.',
                      remaining='Same senior synthesis/manager acceptance; separate integrated positive handoff, genuine current reviewer leaves, actual positive/intended causal negatives/restorations/final positive/resource judgment and full remaining33/34/nine-paper scope.')
        output[tag] = keep('projector-' + tag + '-reader-r9-final-inspection.json', result)
        print(json.dumps(dict(owner=tag, inspection=output[tag], references=len(rows), bytes=sum(v['bytes'] for v in rows))), flush=True)
    bundle = keep('projector-reader-r9-reviewer-final-inspection-bundle.json',
                  dict(status='ready_for_serial_review_registration', round=9, task_revision=1500, task_sha256=TASKSHA,
                       terminal_observation=obsref, inspections=output, native_calls=0, public_validator_calls=0))
    print(json.dumps(dict(bundle=bundle)), flush=True)

if __name__ == '__main__':
    main()
