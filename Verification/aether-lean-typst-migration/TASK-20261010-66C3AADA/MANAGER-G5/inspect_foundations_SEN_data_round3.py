"""Exact finite proposal data/lineage inspection; no native or acceptance call."""
from operate import ROOT, BASE, TASKDIR, ref, state
import datetime
import hashlib
import json
import pathlib

W = TASKDIR / 'artifacts/orchestration/work/G5-FOUNDATIONS-SEN/round3'
CW = W.parent.parent
OUT = BASE / 'foundations-SEN-round3-data-inspection'
assert not OUT.exists()
checked = {}
cache = {}
def load(r):
    p = ROOT / r['path']
    raw = p.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == r['sha256'], r
    checked[r['path']] = dict(path=r['path'], sha256=r['sha256'], bytes=len(raw))
    if r['path'] not in cache:
        cache[r['path']] = json.loads(raw)
    return cache[r['path']]

def at(r):
    d = load(r['leaf'])
    if r['json_pointer']:
        for k in r['json_pointer'].strip('/').split('/'):
            k = k.replace('~1', '/').replace('~0', '~')
            d = d[int(k)] if isinstance(d, list) else d[k]
    return d

def save(name, value):
    p = OUT / name
    with p.open('x') as f:
        json.dump(value, f, indent=2)
        f.write('\n')
    return ref(p)

selection_ref = ref(W / 'data/selection-index.json')
assert selection_ref['sha256'] == '06d5b4b44402685787f585a4b499a5e74af7f50bd0d113d6a429f43852b9d4c4'
selection = load(selection_ref)
packet = load(selection['packet'])
claims = [x for r in selection['claims'] for x in load(r)['claims']]
quals = [x for r in selection['qualifications'] for x in load(r)['qualifications']]
components = load(selection['components'])['components']
mi = load(selection['module_index'])
modules = [load(r) for r in mi['modules']]
assert len(claims) == len({x['claim_id'] for x in claims}) == 63
assert {x['claim_id'] for x in claims} == set(packet['claims'])
assert sum(x['is_home_owner'] for x in claims) == 41
assert sum(x['is_original_open_owner_obligation'] for x in claims) == 21
assert len(quals) == len({x['retained']['requirement_id'] for x in quals}) == 134
assert len(modules) == len({x['module_key'] for x in modules}) == 21
ra = load(ref(CW / 'G5-FOUNDATIONS-RA/round3/review-core.json'))
rb = load(ref(CW / 'G5-FOUNDATIONS-RB/round3/semantic-and-applicability-review.json'))
ramap = {x['claim_id']: x for x in ra['individual_claim_review']}
rbmap = {x['claim_id']: x for x in rb['claims']}
component_map = {x['id']: x for x in components}
qids = set()
for row in claims:
    original = at(row['original_source_row'])
    assert row['claim_id'] == original['claim_id']
    assert all(original[k] == v for k, v in row['frozen_core'].items())
    assert row['responsible_unit'] == original['responsible_later_unit']
    assert row['proposed_shared_home'] == original['proposed_home']
    assert row['all_occurrences']['row'] == row['original_source_row']
    assert row['all_occurrences']['relative_pointer'] == '/occurrences'
    assert row['all_occurrences']['count'] == len(original['occurrences'])
    assert row['all_qualifications'] == original['source_requirement_refs']
    qids.update(x['id'] for x in row['all_qualifications'])
    av = at(row['A_contribution'])
    assert row['A_contribution']['value'] == av
    bv = at(row['B_contribution'])
    assert row['B_contribution']['argument'] == bv['readable_argument']
    assert row['B_contribution']['remaining_duties'] == bv['remaining_duties']
    assert row['B_contribution']['current_selected_module_phase_bindings'] == bv['current_selected_module_phase_bindings']
    assert row['RA_assessment'] == ramap[row['claim_id']]
    assert row['RB_assessment'] == rbmap[row['claim_id']]
    assert row['all_original_obligations_retained'] is True
    assert row['canonical_disposition_changed'] is False and row['new_formalized_checked_credit'] is False
    for component in row['components']:
        assert component in component_map and row['claim_id'] in component_map[component]['claims']
for q in quals:
    assert q['retained'] == at(q['originating_candidate_row'])
    frozen = at(q['retained']['frozen_source_requirement'])
    for key in ('requirement_id', 'source_statement', 'source_domain', 'source_specific_obligation',
                'source_disposition', 'source_classification', 'source_spans', 'accountable_targets',
                'relation', 'status_rule'):
        assert q['retained'][key] == frozen[key]
    assert set(q['retained']['selected_claim_ids']) == set(frozen['canonical_claim_ids']) & set(packet['claims'])
    assert set(q['retained']['outside_assignment_components_retained']) == set(frozen['canonical_claim_ids']) - set(packet['claims'])
    assert q['retained']['new_proof_credit'] is False
assert qids == {x['retained']['requirement_id'] for x in quals}
span_count = 0
for m in modules:
    assert m['phase_data'] == at(m['current_phase_record'])
    source = ROOT / m['source']['path']
    raw = source.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == m['source']['sha256']
    checked[m['source']['path']] = dict(**m['source'], bytes=len(raw))
    lines = raw.splitlines(keepends=True)
    for declaration in m['declarations']:
        lo, hi = declaration['start_line'], declaration['end_line']
        assert 1 <= lo <= hi <= len(lines)
        span = b''.join(lines[lo - 1:hi])
        assert hashlib.sha256(span).hexdigest() == declaration['exact_source_span_sha256']
        assert span.decode() == declaration['exact_source_text']
        span_count += 1
    assert m['selected_in'] == [x['id'] for x in components if m['module_key'] in x['selected_contributions']]
    assert m['alternative_in'] == [x['id'] for x in components if m['module_key'] in x['alternate_contributions']]
    assert m['selected_in'] or m['alternative_in']
contract_ref = ref(W / 'implementer-contract.json')
assert contract_ref['sha256'] == '3a91554d01d36dd5c70d2e503186b2cda4f70ba17ec67481eddb1d8d7f5a84c8'
contract = load(contract_ref)
assert contract['selection'] == selection_ref
s = state()
baseline = s['orchestration']['subtasks']['FOUNDATIONS']['baseline']
assert contract['original_criteria'] == baseline['criteria']
assert contract['protected'] == baseline['protected']
homes = [x['proposed_home'] for x in contract['proposed_homes']]
assert len(homes) == len(set(homes)) == 15
assert set(homes) == {x for x in baseline['writes'] if not x.startswith('Verification/')}
for item in contract['proposed_homes']:
    assert item['preimage'] is None and item['absence_observed'] is True
    assert not (ROOT / item['proposed_home']).exists() and not (ROOT / item['proposed_home']).is_symlink()
assert set(x['proposed_home'] for x in components) <= set(homes)
assert contract['new_laws_or_limits'] is False
assert ref(W / 'data/selection-index.json') == selection_ref
OUT.mkdir()
read_packets = []
for i in range(0, len(claims), 21):
    rows = [{k: x[k] for k in ('claim_id', 'responsible_unit', 'is_home_owner',
              'is_original_open_owner_obligation', 'senior_selection', 'components',
              'component_specific_duties')} for x in claims[i:i+21]]
    read_packets.append(save('selection-read-%02d.json' % (i // 21 + 1), rows))
result = dict(status='exact_data_lineage_preservation_passed_semantic_selection_review_continues',
    selection=selection_ref, implementer_contract=contract_ref,
    counts=selection['counts'], donor_source_declaration_spans_verified=span_count,
    all_63_frozen_cores_and_two_candidate_reviewer_contributions_equal=True,
    all_134_qualifications_preserved_with_outside_scope=True,
    all_21_donor_phase_records_and_source_spans_equal=True,
    all_15_destinations_absent_and_exact_original_scope=True,
    manual_read_packets=read_packets, references=list(checked.values()),
    reference_count=len(checked), reference_bytes=sum(x['bytes'] for x in checked.values()),
    limits='Source/record identity and finite data comparison only. No native run, formal/Research reader replay, independent target approval, proposal acceptance or semantic equivalence of newly composed interfaces is inferred.',
    source=ref(pathlib.Path(__file__)), created_at=datetime.datetime.now(datetime.timezone.utc).isoformat())
result_ref = save('result.json', result)
print(json.dumps({'result': result_ref, 'references': len(checked), 'source_spans': span_count}))
