"""Prepare or seal the selected nine-work local release through its installed owner."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import edition_delivery as builds
import edition_publication as publication
import edition_records as ed
import edition_review as review
import native_delivery as native
import records_v2 as legacy
from source_records import ROOT, reference


def prepare_descriptors(ledger, selection, rows):
    """Run disjoint installed descriptor owners before assembling the shared offer."""
    held = hashlib.sha256(ledger.raw).hexdigest()
    binding = json.dumps(ledger.binding)

    def prepare_one(row):
        args = [sys.executable, '-B', __file__, 'describe', binding, selection['path'], row['work_id'], held]
        result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
        assert result.returncode == 0, (row['work_id'], result.returncode, result.stderr)
        prepared = json.loads(result.stdout)
        print(json.dumps({'descriptor': row['work_id'], 'parts': prepared['part_count']}), flush=True)
        return prepared

    with ThreadPoolExecutor(max_workers=4) as workers:
        descriptors = list(workers.map(prepare_one, rows))
    ledger.unchanged()
    return descriptors


def reading_guide(ledger, value, entries):
    name = Path(value['reading_guide_path'])

    def link(label, destination):
        return f'[{label}]({os.path.relpath(destination, name.parent)})'

    text = [
        '# Reading the Æther-flow manuscripts', '',
        'Use each work’s versioned PDF links in the listed order. The legacy comprehensive PDF opens Part 1.',
        'The selected family record identifies the complete locally installed editions.', '',
        'When a printed PDF wraps its relative guide path, join the visible path segments without spaces.', '',
        link('Current family record', publication.FAMILY) + ' · '
        + link('Retained v2 reading guide', value['archival_guide']['path']), '',
    ]
    for entry in entries:
        row = entry['row']
        text.extend((f"## {entry['manifest']['title']}", '',
                     link('Editable composition', row['source']['path']) + ' · '
                     + link('Guide and technical companions', row['guide']['path']), ''))
        for declaration, pdf in entry['parts']:
            position = declaration['position']
            composition = legacy.composition(declaration['composition'], ledger.reads)
            text.append('- ' + link(f'Part {position} PDF', pdf['path']) + ' · '
                        + link('Editable part', composition['entrypoint']['path']))
        text.append('')
    text.extend(('The individual guides identify the prerequisites, bibliography and supporting evidence. '
                 'The prior complete editions remain available from the retained guide. '
                 'The manuscripts retain the distinction between adopted GR and open source recovery.', ''))
    data = '\n'.join(text).encode()
    assert data and name.as_posix() in ledger.actor['fit']['writes']
    target = publication._path(name.as_posix())
    result = {'path': name.as_posix(), 'sha256': hashlib.sha256(data).hexdigest(), 'mode': 0o644}
    current_target = publication._image(ledger, name.as_posix())
    if current_target != result:
        assert current_target == publication._absent(name.as_posix())
        publication._save_bytes(ledger, data, current_target, result)
    assert native.ref(target) == {key: result[key] for key in ('path', 'sha256')}
    return native.ref(target)


def prepare(ledger, scope, selection, value):
    reads = ledger.reads
    owner = ledger.actor
    identifier = value['publication_id']
    retained = ed._read_ref(value['previous_family'], reads)
    rows = value['rows']
    assert tuple(row['work_id'] for row in rows) == tuple(legacy.FAMILY_OUTPUTS)
    assert tuple(row['document_id'] for row in retained['documents']) == tuple(legacy.FAMILY_OUTPUTS)
    expected = value['expected_pointer']
    publication._exact(ledger, expected)
    admission = publication.capture_admission(ledger.binding, identifier)
    descriptors = prepare_descriptors(ledger, selection, rows)
    entries, publications, aliases, documents = [], [], [], []
    shared_edges = {}
    for position, (row, old, descriptor_offer) in enumerate(zip(rows, retained['documents'], descriptors, strict=True), 1):
        assert row['position'] == position and row['accepted'] in owner['context']
        assert row['work_id'] == old['document_id'] and row['alias']['path'] == old['pdf_path']
        assert row['package_root'] in owner['fit']['writes']
        assert publication._absent(row['package_root'] + '/edition.json') == publication._image(
            ledger, row['package_root'] + '/edition.json')
        manifest = ed.read_record(row['manifest'], 'edition_manifest', reads, family='artifact')
        accepted = ed.read_record(row['accepted'], 'accepted_edition', reads)
        descriptor = ed.read_record(descriptor_offer['staged'], 'published_edition', reads)
        assert accepted['manifest'] == row['manifest'] and manifest['logical_composition'] == row['composition']
        assert descriptor['reading_guide'] == row['guide'] and descriptor['predecessor_edition'] == row['predecessor']
        declarations = publication._rows(manifest['parts'], row['manifest'], reads, 'part', row['composition'])
        installed = publication._rows(descriptor['installed_parts'], descriptor_offer['staged'], reads,
                                      'installed_part', row['accepted'])
        matched = []
        for declaration, part in ed._joined_rows(declarations, installed, 'family_reading_guide_part_coverage'):
            assert declaration['destination'] == part['pdf']['path']
            matched.append((declaration, part['pdf']))
            composition = legacy.composition(declaration['composition'], reads)
            for item in publication._rows(declaration['inputs'], row['manifest'], reads, 'input',
                                          declaration['composition']):
                dependency = item['source']
                if Path(dependency['path']).is_relative_to('aether-flow-ontology/publication/shared'):
                    consumer = composition['entrypoint']
                    edge = dependency['path'], consumer['path']
                    shared_edges[edge] = {'dependency': dependency, 'consumer': consumer}
        assert matched and len(matched) == descriptor_offer['part_count']
        first_result = next(publication._rows(accepted['part_results'], row['accepted'], reads,
                                              'part_result', row['manifest']))
        first_part = ed.read_record(first_result['candidate'], 'part_candidate', reads)
        predecessor = row['prior_pdf']
        assert row['alias']['sha256'] == predecessor['sha256']
        publication._exact(ledger, {**row['alias'], 'mode': row['alias_mode']}, pdf=True)
        aliases.append({'position': position, 'work_id': row['work_id'], 'path': row['alias']['path'],
                        'expected_sha256': row['alias']['sha256'], 'mode': row['alias_mode'],
                        'predecessor_pdf': predecessor, 'candidate_pdf': first_part['pdf']})
        publications.append({'position': position, 'work_id': row['work_id'], 'accepted_edition': row['accepted'],
                             'expected_installed_descriptor': descriptor_offer['staged'], 'predecessor_edition': row['predecessor']})
        explanation = ed.read_record(manifest['explanation'], 'explanation', reads, family='research')
        document = {key: old[key] for key in ('document_id', 'pdf_path', 'role', 'audience', 'role_source',
                    'formal_coverage', 'original_source', 'original_pdf', 'original_pdf_status',
                    'scientific_status', 'task_status', 'distribution_status')}
        document.update(entrypoint=row['source'], composition=row['composition'],
                        correspondence=[explanation['correspondence'], accepted['fidelity']],
                        build_status='current_compatible_build', visual_status='every_page_reviewed_current',
                        current_edition=descriptor_offer['selected'], predecessor_edition=row['predecessor'])
        documents.append(document)
        entries.append({'row': row, 'manifest': manifest, 'parts': matched})
    assert len(documents) == 9
    ledger.unchanged()
    reading = reading_guide(ledger, value, entries)
    folder = Path(scope) / 'publications' / identifier
    with builds._lock(folder):
        shared = builds._write_table(folder / 'shared-dependencies', 'dependency', reading, [
            {'position': i, **edge} for i, edge in enumerate(shared_edges.values(), 1)])
        family = {key: retained[key] for key in ('family_id', 'role', 'root', 'conventions',
                  'overlap', 'bibliography_evidence')}
        assert retained['version'] != value['family_version']
        family.update(schema_version=3, kind='family', schema=ed.schema_ref('research'),
                      version=value['family_version'], documents=documents,
                      shared_dependencies=shared, reading_guide=reading, previous_family=value['previous_family'],
                      publication_id=identifier)
        assert all(doc['formal_coverage'] == old['formal_coverage'] for doc, old in
                   zip(documents, retained['documents'], strict=True))
        assert family['overlap'] == retained['overlap']
        for operand in legacy.refs(family):
            if operand in [doc['current_edition'] for doc in documents]:
                continue
            reference(operand, reads)
        successor = builds._keep(folder / 'family-pointer-candidate.json', ed.shape(family, 'family', family='research'))
        release_set = builds._write_table(folder / 'release', 'release', successor, publications)
        alias_set = builds._write_table(folder / 'aliases', 'alias', successor, aliases)
        offer = {'publication_id': identifier, 'owner': ledger.binding, 'baseline': owner['baseline'],
                 'round': owner['round'], 'target': publication.FAMILY, 'expected_pointer': expected,
                 'family_candidate': successor, 'release_set': release_set, 'aliases': alias_set}
        assert set(offer) == set(publication.RELEASE_FIELDS)
        proposal = builds._keep(folder / 'proposal.json', {
            'schema_version': 1, 'kind': 'family_publication_proposal', 'selection': selection,
            'owner_admission': admission, 'offer': offer})
    ledger.unchanged()
    publication._exact(ledger, expected)
    return {'proposal': proposal, 'family': successor, 'reading_guide': reading, 'workspace': str(Path(scope).relative_to(ROOT))}


def seal(ledger, scope, selection, value, approval_path):
    identifier = value['publication_id']
    folder = Path(scope) / 'publications' / identifier
    proposal = review._ref(folder / 'proposal.json', ledger.reads)
    body = ed._read_ref(proposal, ledger.reads)
    assert body['selection'] == selection and body['owner_admission']['path'] == builds._rel(folder / 'admission.json')
    approval = review._ref(approval_path, ledger.reads)
    expected = {'schema_version': 1, 'kind': 'edition_publication_approval', **body['offer']}
    assert ed._read_ref(approval, ledger.reads) == expected
    _, event = ledger.artifact(approval, ledger.o['manager_id'])
    assert ledger.historical(ledger.binding, body['owner_admission'])['revision'] < event['revision']
    with builds._lock(folder):
        request = builds._keep(folder / 'publication-request.json', {
            'schema_version': 2, 'kind': 'publication_request', **body['offer'],
            'owner_admission': body['owner_admission'], 'internal_acceptance': approval})
    ledger.unchanged()
    return {'request': request, 'approval': approval, 'proposal': proposal,
            'anchor_manifest': value['rows'][0]['manifest']}


operation, binding_json, selection_path, *extra = sys.argv[1:]
binding = json.loads(binding_json)
ledger = review._Ledger(binding)
selected = review._ref(selection_path, ledger.reads)
assert selected in ledger.actor['context']
value = ed._read_ref(selected, ledger.reads)
scope = ledger.stage(publication.STEPS[publication.FAMILY])
if operation == 'describe':
    work, head = extra
    assert hashlib.sha256(ledger.raw).hexdigest() == head
    row, = [item for item in value['rows'] if item['work_id'] == work]
    assert row['accepted'] in ledger.actor['context']
    result = publication.prepare_descriptor(ledger.binding, row['accepted'])
    ledger.unchanged()
elif operation == 'prepare':
    assert not extra
    result = prepare(ledger, scope, selected, value)
else:
    assert operation == 'seal' and len(extra) == 1
    result = seal(ledger, scope, selected, value, extra[0])
print(json.dumps(result), flush=True)
