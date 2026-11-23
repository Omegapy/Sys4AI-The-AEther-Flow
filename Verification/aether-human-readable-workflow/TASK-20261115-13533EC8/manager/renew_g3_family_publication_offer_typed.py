"""Prepare a fresh publication admission from the same publisher's settled offer."""

import json
from pathlib import Path
import sys

import edition_delivery as builds
import edition_publication as publication
import edition_records as edition
import edition_review as review
from native_delivery import ref as native_ref
import records_v2 as legacy
from source_records import ROOT, reference


def retained_inputs(ledger, scope, selection, previous_offer, value):
    reads = ledger.reads
    prior = edition._read_ref(previous_offer, reads)
    assert set(prior) == {'schema_version', 'kind', 'selection', 'owner_admission', 'offer'}
    assert type(prior['schema_version']) is int and prior['schema_version'] == 1
    assert prior['kind'] == 'family_publication_proposal'
    earlier = edition._read_ref(prior['selection'], reads)
    original = prior['offer']
    assert set(original) == set(publication.RELEASE_FIELDS)
    assert prior['selection'] in ledger.actor['context'] and selection != prior['selection']
    old_identifier = original['publication_id']
    assert old_identifier == earlier['publication_id'] != value['publication_id']
    assert {**earlier, 'publication_id': value['publication_id']} == value
    old_folder = Path(scope) / 'publications' / old_identifier
    assert ROOT / previous_offer['path'] == old_folder / 'proposal.json'
    assert ROOT / prior['owner_admission']['path'] == old_folder / 'admission.json'
    assert native_ref(old_folder / 'admission.json') == prior['owner_admission']
    assert not (old_folder / 'head.json').exists()
    assert not (old_folder / 'publication-request.json').exists()
    assert original['owner'] == ledger.binding
    assert (original['baseline'], original['round']) == (ledger.actor['baseline'], ledger.actor['round'])
    assert original['target'] == publication.FAMILY and original['expected_pointer'] == value['expected_pointer']
    publication._exact(ledger, value['expected_pointer'])

    family_ref = original['family_candidate']
    family = edition.read_record(family_ref, 'family', reads, family='research')
    assert family['publication_id'] == old_identifier and family['previous_family'] == value['previous_family']
    assert family['reading_guide']['path'] == value['reading_guide_path']
    reference(family['reading_guide'], reads)
    documents = publication._selected_documents(family, publication.FAMILY)
    scoped_reads = (scope.relative_to(ROOT).as_posix(),)
    release = list(publication._rows(original['release_set'], previous_offer, scoped_reads,
                                     'release', family_ref))
    aliases = list(publication._rows(original['aliases'], previous_offer, scoped_reads,
                                     'alias', family_ref))
    for position, (selected, row, alias) in enumerate(zip(value['rows'], release, aliases, strict=True), 1):
        work = selected['work_id']
        assert all(item['position'] == position and item['work_id'] == work for item in (selected, row, alias))
        assert row['accepted_edition'] == selected['accepted'] and selected['accepted'] in ledger.actor['context']
        assert row['predecessor_edition'] == selected['predecessor']
        assert (alias['path'], alias['expected_sha256'], alias['mode']) == (
            selected['alias']['path'], selected['alias']['sha256'], selected['alias_mode'])
        assert alias['predecessor_pdf'] == selected['prior_pdf']
        descriptor = edition.read_record(row['expected_installed_descriptor'], 'published_edition', reads)
        assert descriptor['owner'] == ledger.binding and descriptor['accepted_edition'] == selected['accepted']
        assert descriptor['package_root'] == selected['package_root']
        assert descriptor['package_root'] in ledger.actor['fit']['writes']
        expected_descriptor = {'path': selected['package_root'] + '/edition.json',
                               'sha256': row['expected_installed_descriptor']['sha256']}
        assert documents[work]['current_edition'] == expected_descriptor
        assert documents[work]['composition'] == selected['composition']
        assert documents[work]['predecessor_edition'] == selected['predecessor']
        assert not publication._path(expected_descriptor['path']).exists()
    assert len(release) == len(aliases) == len(documents) == 9
    assert family['reading_guide']['path'] in ledger.actor['fit']['writes']
    ledger.unchanged()
    return original, family, release, aliases


def shared_build_edges(selection, reads):
    """Derive the typed shared dependencies from the original part input tables."""
    shared_root = Path('aether-flow-ontology/publication/shared')
    edges = {}
    for row in selection['rows']:
        manifest_ref = row['manifest']
        manifest = edition.read_record(manifest_ref, 'edition_manifest', reads, family='artifact')
        assert manifest['logical_composition'] == row['composition']
        declarations = publication._rows(manifest['parts'], manifest_ref, reads, 'part', row['composition'])
        for declaration in declarations:
            composition_ref = declaration['composition']
            consumer = legacy.composition(composition_ref, reads)['entrypoint']
            for input_row in publication._rows(declaration['inputs'], manifest_ref, reads, 'input', composition_ref):
                dependency = input_row['source']
                if Path(dependency['path']).is_relative_to(shared_root):
                    pair = dependency['path'], consumer['path']
                    edges[pair] = {'dependency': dependency, 'consumer': consumer, 'kind': 'build'}
    definitions = edition.schema('native')
    rows = []
    for position, edge in enumerate(edges.values(), 1):
        row = {'position': position, **edge}
        edition._shape(row, 'dependency_row', definitions)
        edition._dependency_row(row, reads)
        rows.append(row)
    return rows


def main(binding_json, selection_path, previous_offer_path):
    binding = json.loads(binding_json)
    ledger = review._Ledger(binding)
    scope = ledger.stage(publication.STEPS[publication.FAMILY])
    selection = review._ref(selection_path, ledger.reads)
    previous = review._ref(previous_offer_path, ledger.reads)
    assert selection in ledger.actor['context'] and previous in ledger.actor['context']
    value = edition._read_ref(selection, ledger.reads)
    original, family, release, aliases = retained_inputs(ledger, scope, selection, previous, value)
    dependencies = shared_build_edges(value, ledger.reads)

    identifier = value['publication_id']
    admission = publication.capture_admission(binding, identifier)
    folder = scope / 'publications' / identifier
    with builds._lock(folder):
        ledger.unchanged()
        assert not (folder / 'head.json').exists()
        shared = builds._write_table(folder / 'shared-dependencies', 'dependency',
                                    family['reading_guide'], dependencies)
        renewed = {**family, 'publication_id': identifier, 'shared_dependencies': shared}
        successor = builds._keep(folder / 'family-pointer-candidate.json', edition.shape(renewed, 'family', family='research'))
        reopened = publication._rows(shared, successor, ledger.reads, 'dependency', family['reading_guide'])
        assert list(reopened) == dependencies
        release_set = builds._write_table(folder / 'release', 'release', successor, release)
        alias_set = builds._write_table(folder / 'aliases', 'alias', successor, aliases)
        offer = {**original, 'publication_id': identifier, 'family_candidate': successor,
                 'release_set': release_set, 'aliases': alias_set}
        proposal = builds._keep(folder / 'proposal.json', {
            'schema_version': 1, 'kind': 'family_publication_proposal', 'selection': selection,
            'owner_admission': admission, 'offer': offer,
        })
    ledger.unchanged()
    publication._exact(ledger, value['expected_pointer'])
    print(json.dumps({'proposal': proposal, 'family': successor, 'reading_guide': family['reading_guide'],
                      'retained_preparation': previous}), flush=True)


if __name__ == '__main__':
    main(*sys.argv[1:])
