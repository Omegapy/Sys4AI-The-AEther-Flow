"""Reopen the exact current Foundations source, claim map and native draft."""

from collections import Counter
import difflib
import re

import native_delivery
import records_v2 as records
from prepare_model_identity_public import load
from source_records import reference
from task_operations import ROOT, read


def claim_rows(index_ref):
    index = load(index_ref)
    rows = [row for shard in index['shards'] for row in load(shard)['claims']]
    assert [row['claim_id'] for row in rows] == index['ordered_claim_ids']
    assert len({row['claim_id'] for row in rows}) == len(rows)
    return index, rows


def verify(release_ref, source_ref, archived, index_ref, manifest_ref, candidate_ref):
    release = load(release_ref)
    assert release['status'] == 'released_exact_outcome_bound_foundations_draft'
    before = release['entrypoint_preimage']
    assert source_ref['path'] == before['path'] and source_ref['sha256'] != before['sha256']
    assert archived['sha256'] == before['sha256'] and reference(archived).is_relative_to(ROOT / release['work_scope'])
    preimage, current = (read(item).decode('utf-8') for item in (archived, source_ref))
    label_pattern = r'<([a-z][a-z0-9-]+)>'
    cite_pattern = r'(?<![\w-])@([A-Za-z][A-Za-z0-9_-]*)'
    labels = re.findall(label_pattern, current)
    assert labels == re.findall(label_pattern, preimage) and len(set(labels)) == len(labels) == 33
    current_cites = Counter(re.findall(cite_pattern, current))
    assert current_cites == Counter(re.findall(cite_pattern, preimage))
    assert set(current_cites) - set(labels) == set(release['citation_keys'])
    for item in [release['original_tex'], release['canonical_pdf_preimage'], release['claim_map_base'],
                 release['retained_shared_pins'], *release['retained_includes'], *release['retained_templates'],
                 *release['retained_bibliography'], *release['retained_fonts']]:
        reference(item)

    old_index, old_rows = claim_rows(release['prior_correspondence'])
    index, rows = claim_rows(index_ref)
    assert index['ordered_claim_ids'] == old_index['ordered_claim_ids'] and len(rows) == 63
    assert sum(bool(row['home_owner']) for row in rows) == 41
    assert sum('individual_duty' in row for row in rows) == 21
    assert sum(row['source_occurrences']['count'] for row in rows) == 1008
    assert sum(len(row['foundations_source_occurrences']) for row in rows) == 83
    assert len({row['native_locator']['label'] for row in rows}) == 26
    fixed = ('claim_id', 'responsible_unit', 'home_owner', 'home', 'frozen_source_claim', 'source_occurrences',
             'foundations_source_occurrences', 'source_requirements', 'exact_selected_statement', 'premises_and_scope',
             'retained_argument', 'selected_current_evidence')
    by_claim = {}
    for previous, row in zip(old_rows, rows, strict=True):
        assert all(row[key] == previous[key] for key in fixed), row['claim_id']
        locator = row['native_locator']
        assert locator['label'] == previous['native_locator']['label'] and locator['span']['source'] == source_ref
        records.locator(locator, document={'document_id': 'aether-flow-foundations', 'composition': index['composition']})
        for occurrence in row['foundations_source_occurrences']:
            records.span({key: occurrence[key] for key in ('source', 'start_line', 'end_line', 'span_sha256')})
        if 'individual_duty' in previous:
            assert row['individual_duty']['id'] == previous['individual_duty']['id']
        by_claim[row['claim_id']] = row
    tensor = by_claim['G05T']
    old_tensor = next(row for row in old_rows if row['claim_id'] == 'G05T')
    assert tensor['responsible_unit'] == 'TASK-016' and tensor['current_evidence']['status'] == 'geometry_owner_tensor_correspondence_open'
    assert tensor['current_evidence']['retained_exact_duty'] == old_tensor['retained_or_later_duty']
    assert all(tensor['current_evidence'][key] == value for key, value in old_tensor['current_evidence'].items() if key != 'status')
    proof = release['decomposition_disposition']['formal_record']
    assert release['decomposition_disposition']['status'] == 'publicly_checked_four_exact_theorems'
    selected_proofs = {'F10': release['logic_proof'], 'D29': release['model_proof'], 'G06': release['projector_proof'],
                       'G07': release['projector_proof'], 'G11': proof}
    for claim, evidence in selected_proofs.items():
        assert evidence in list(records.refs(by_claim[claim]['current_evidence'])), claim
    for name in ('A04', 'F01', 'D17', 'R03'):
        item = by_claim[name]
        assert release['individual_resource_dispositions'] in list(records.refs(item)), name
        assert item['individual_duty']['id'] == f'OB-{name}'
    proof_counts = [len(records.leaf(item, 'formal_check')['exports']) for item in (
        release['logic_proof'], release['model_proof'], release['projector_proof'], proof,
    )]
    assert proof_counts == [8, 9, 2, 4]
    logic = load(release['logic_handoff'])
    logic_returns = [item['result'] for key, item in logic['public_operations'].items() if key.startswith('definition-')]
    assert len(logic_returns) == 4 and len(release['model_statement_returns']) == 2
    statement_returns = [*logic_returns, *release['model_statement_returns']]
    for item in statement_returns:
        returned = load(item)['actual_return']
        assert returned['status'] == 'current' and returned['proof'] == 'unverified'

    record, manifest, scope = native_delivery._inspect(reference(candidate_ref), reviewed=False, science=False)
    assert record['state'] == 'pending_review' and record['manifest'] == manifest_ref and record['owner'] == release['binding']
    assert scope == ROOT / release['work_scope'] and record['runtime'] == release['native_draft_runtime']
    assert manifest['limits'] == release['native_draft_limits'] and manifest['runtime_profile'] == release['native_draft_runtime']
    entry, = manifest['documents']
    assert entry['id'] == 'aether-flow-foundations' and entry['channel'] == 'research_draft'
    assert entry['composition'] == index['composition'] and entry['entrypoint'] == source_ref['path']
    composition = records.composition(entry['composition'])
    assert composition['entrypoint'] == source_ref and composition['includes'] == release['retained_includes']
    assert composition['templates'] == release['retained_templates'] and composition['bibliography'] == release['retained_bibliography']
    assert composition['fonts'] == release['retained_fonts']
    assert [row['label'] for row in native_delivery.label_inventory(entry['composition'])['labels']] == labels
    expected = [index_ref, *index['shards']]
    assert all(item in [row['source'] for row in entry['dependencies'] if row['role'] == 'correspondence'] for item in expected)
    doc, = record['documents']
    pdf, = doc['outputs']
    assert doc['page_count'] == len(doc['page_previews']) > 0
    return {
        'claim_counts': {'selected': 63, 'owned': 41, 'duty_records': 21, 'local_occurrences': 83, 'labels': 33},
        'current_theorems': sum(proof_counts), 'statement_only_declarations': len(statement_returns),
        'exact_proof_records': selected_proofs, 'draft_pdf': pdf, 'draft_page_count': doc['page_count'],
        'source_delta': ''.join(difflib.unified_diff(preimage.splitlines(keepends=True), current.splitlines(keepends=True),
                                                     fromfile='exact-preimage', tofile='current-Foundations')),
        'composition': entry['composition'], 'label_inventory': composition['label_inventory'],
        'claim_correspondence': index_ref, 'claim_correspondence_shards': index['shards'],
        'draft_manifest': manifest_ref, 'draft_candidate': candidate_ref,
    }
