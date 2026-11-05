"""Exact private manager row comparison; manual science reading remains separate."""
from pathlib import Path
import hashlib
import json

ROOT = Path.cwd()
BASE = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5'
WORK = ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work'
OUT = BASE / 'foundations-round3-private-row-inspection'
OUT.mkdir(exist_ok=False)
checked = {}
cache = {}
def ref(path):
    return {'path': path.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
def load(binding):
    path = ROOT / binding['path']
    assert ref(path) == {key: binding[key] for key in ('path', 'sha256')}
    checked[binding['path']] = {**ref(path), 'bytes': path.stat().st_size}
    if binding['path'] not in cache:
        cache[binding['path']] = json.loads(path.read_bytes())
    return cache[binding['path']]
def row(binding):
    value = load(binding['leaf'])
    for key in binding['json_pointer'].split('/')[1:]:
        key = key.replace('~1', '/').replace('~0', '~')
        value = value[int(key)] if type(value) is list else value[key]
    return value
def save(name, value):
    p = OUT / name
    with p.open('x') as f:
        json.dump(value, f, indent=2, ensure_ascii=False)
        f.write('\n')
    return ref(p)

packet = load({'path': str((WORK / 'G5-CORPUS-SEN/round4/data/packet-TASK-015.json').relative_to(ROOT)), 'sha256': 'f57860cc0ce69e1f48921510d8d9342893147254ad0133228853dcb5d736e88d'})
ai = load({'path': str((WORK / 'G5-FOUNDATIONS-A/round3/data/source-correspondence-v2/index.json').relative_to(ROOT)), 'sha256': '2026f2cb5dae2126a6f46d283b2f063720a0c99c825063e5b2094a092ba501c6'})
bi = load({'path': str((WORK / 'G5-FOUNDATIONS-B/round3/claim-final-data/index.json').relative_to(ROOT)), 'sha256': '9ea32964806093ce084ff0d74e653010e6bc9ce520943b35a0ac5bd3a33d0545'})
notes = load({'path': str((WORK / 'G5-FOUNDATIONS-A/round3/data/claim-notes-final.json').relative_to(ROOT)), 'sha256': '24935bcf6ee9ac01e1869fcef9e2131c9116e4f9644eae8244e49bbb1e7fd8ec'})['notes']
ac = [r for b in ai['claim_shards'] for r in load(b)['claims']]
bc = [r for b in bi['claim_shards'] for r in load(b)['claims']]
assert len(ac) == len(bc) == len(notes) == len(packet['claims']) == 63
assert set(r['id'] for r in ac) == set(r['claim_id'] for r in bc) == set(notes) == set(packet['claims'])
assert ai['selected_claims'] == bi['selected_claims'] == packet['claims']
assert ai['home_owner_claims'] == bi['home_owner_claims'] == packet['home_owner_claims']
assert ai['open_home_owner_obligations'] == bi['original_open_owner_obligations']
am = {r['id']: r for r in ac}
bm = {r['claim_id']: r for r in bc}
compared = []
for cid in packet['claims']:
    ar, br = am[cid], bm[cid]
    binding = packet['claim_leaf_bindings'][cid]
    actual = row(binding)
    assert actual['claim_id'] == cid and ar['binding'] == br['selected_source_row'] == binding
    assert ar['source_record'] == actual
    assert all(value == actual[key] for key, value in br['core'].items())
    assert br['source_qualifications'] == actual['source_requirement_refs']
    assert br['canonical_disposition_changed'] is False and br['new_formalized_checked_credit'] is False
    compared.append({'claim_id': cid, 'statement': actual['statement'], 'domain_and_assumptions': actual['domain_and_assumptions'], 'disposition': actual['disposition'], 'obligation': actual['obligation'], 'A_argument_and_duty': notes[cid], 'B_argument': br['readable_argument'], 'B_remaining_duties': br['remaining_duties'], 'B_candidate_state': br['candidate_state'], 'source_binding': binding})
aq = [r for b in ai['source_requirement_shards'] for r in load(b)['source_requirements']]
bq = [r for b in bi['qualification_shards'] for r in load(b)['qualifications']]
assert len(aq) == len(bq) == 134
assert len({r['id'] for r in aq}) == len({r['requirement_id'] for r in bq}) == 134
aqm, bqm = {r['id']: r for r in aq}, {r['requirement_id']: r for r in bq}
assert set(aqm) == set(bqm)
qualifications = []
keys = ('source_statement', 'source_domain', 'source_specific_obligation', 'source_disposition', 'source_classification', 'source_spans', 'accountable_targets', 'relation', 'status_rule')
for qid in sorted(aqm):
    ar, br = aqm[qid], bqm[qid]
    assert ar['binding'] == br['frozen_source_requirement']
    actual = row(ar['binding'])
    assert ar['source_record'] == actual
    assert all(br[key] == actual[key] for key in keys)
    assert br['all_canonical_claim_ids'] == actual['canonical_claim_ids']
    assert set(ar['selected_claim_ids']) == set(br['selected_claim_ids']) == set(actual['canonical_claim_ids']).intersection(packet['claims'])
    assert br['new_proof_credit'] is False
    qualifications.append({'requirement_id': qid, 'selected_claim_ids': br['selected_claim_ids'], **{key: actual[key] for key in ('source_statement', 'source_domain', 'source_specific_obligation', 'source_disposition')}, 'binding': ar['binding']})
claim_reads = [save(f'claim-comparison-{start // 21 + 1:02d}.json', compared[start:start + 21]) for start in range(0, 63, 21)]
qualification_reads = [save(f'qualifications-{start // 34 + 1:02d}.json', qualifications[start:start + 34]) for start in range(0, 134, 34)]
result = save('result.json', {'status': 'exact_row_and_coverage_comparison_passed_manual_review_pending', 'source': ref(Path(__file__)), 'selected_claims': 63, 'home_owner_claims': 41, 'open_owner_obligations': 21, 'source_qualifications': 134, 'claim_read_packets': claim_reads, 'qualification_read_packets': qualification_reads, 'checked_references': list(checked.values()), 'mismatches': [], 'limits': 'Exact equality/coverage only, not proof or semantic acceptance. No native operations, public validator invocation, current reviewer body read or relay.'})
print(json.dumps({'result': result, 'references': len(checked), 'claims': 63, 'qualifications': 134}), flush=True)
