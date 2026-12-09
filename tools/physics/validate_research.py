#!/usr/bin/env python3
"""Read-only exact-source research records; schema validity is not proof."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re

from source_records import (ROOT, admitted_scope, local_path, retained_scope,
                            freshness, safe_relative, sha, reference, RecordError, require, load_json)

SCHEMA_PATH = ROOT / 'tools/physics/schema/research-manifest-v1.json'


def check_shape(value, spec, definitions):
    """Check only the bounded JSON Schema subset used by this domain schema."""
    if 'anyOf' in spec:
        for alternative in spec['anyOf']:
            try:
                check_shape(value, alternative, definitions)
                return
            except RecordError:
                pass
        raise RecordError('field_alternatives')
    if '$ref' in spec:
        return check_shape(value, definitions[spec['$ref'].split('/')[-1]], definitions)
    types = {'object': dict, 'array': list, 'string': str, 'integer': int,
             'boolean': bool, 'null': type(None)}
    accepted = spec.get('type')
    if accepted:
        accepted = [accepted] if isinstance(accepted, str) else accepted
        require(any(type(value) is types[k] for k in accepted), 'field_type')
    if 'const' in spec:
        require(value == spec['const'], 'field_const')
    if 'enum' in spec:
        require(value in spec['enum'], 'field_enum')
    if isinstance(value, dict) and 'properties' in spec:
        require(set(spec.get('required', [])) <= set(value), 'required_field')
        if spec.get('additionalProperties') is False:
            require(set(value) <= set(spec['properties']), 'unknown_field')
        for key, item in value.items():
            if key in spec['properties']:
                check_shape(item, spec['properties'][key], definitions)
    if isinstance(value, list):
        require(len(value) >= spec.get('minItems', 0), 'empty_required_list')
        if spec.get('uniqueItems'):
            require(len({json.dumps(x, sort_keys=True) for x in value}) == len(value), 'duplicate_item')
        for item in value:
            check_shape(item, spec['items'], definitions)
    if isinstance(value, str):
        require(len(value) >= spec.get('minLength', 0) and
                (not spec.get('minLength') or bool(value.strip())), 'empty_required_string')
        if 'pattern' in spec:
            require(re.fullmatch(spec['pattern'], value) is not None, 'field_pattern')
    if type(value) is int and 'minimum' in spec:
        require(value >= spec['minimum'], 'field_minimum')


def document_locator(value, document, reads=None):
    declared = [document['entrypoint']] + document['fragments']
    require({'path':value['path'], 'sha256':value['sha256']} in declared and
            value['label_source'] in declared, 'locator_document_source_mismatch')
    return locator(value, document['problem_root'], reads)


def locator(value, problem_root, reads=None):
    path = reference({'path': value['path'], 'sha256': value['sha256']}, reads)
    require(value['path'].startswith(problem_root + '/') and path.suffix == '.tex',
            'locator_root_or_format')
    source = path.read_text(encoding='utf-8')
    label_path = reference(value['label_source'], reads)
    require(value['label_source']['path'].startswith(problem_root + '/') and
            label_path.suffix == '.tex', 'label_root_or_format')
    # Only a declared direct input/include can provide a label for this source.
    clean = re.sub(r'(?<!\\)%[^\n]*', '', source)
    includes = []
    for raw in re.findall(r'\\(?:input|include)\s*\{([^{}]+)\}', clean):
        relative = safe_relative(raw if Path(raw).suffix else raw + '.tex')
        includes.append(local_path(path.parent / relative, regular=True))
    require(label_path == path or label_path in includes, 'label_not_in_document_composition')
    labels = re.sub(r'(?<!\\)%[^\n]*', '', label_path.read_text(encoding='utf-8'))
    require(('\\label{' + value['label'] + '}') in labels,
            'missing_label')
    lines = source.splitlines(keepends=True)
    start, end = value['start_line'], value['end_line']
    require(type(start) is int and type(end) is int and 1 <= start <= end <= len(lines),
            'locator_lines')
    import hashlib
    require(hashlib.sha256(''.join(lines[start - 1:end]).encode()).hexdigest()
            == value['span_sha256'], 'locator_span_changed')
    return path


def source_locator(value, reads=None):
    """An exact question/source span; scientific claim locators also need labels."""
    schema = json.loads(SCHEMA_PATH.read_text())['$defs']
    check_shape(value, schema['source_span'], schema)
    path = reference({'path':value['path'], 'sha256':value['sha256']}, reads)
    lines = path.read_text(encoding='utf-8').splitlines(keepends=True)
    start, end = value['start_line'], value['end_line']
    require(1 <= start <= end <= len(lines), 'source_span_lines')
    import hashlib
    require(hashlib.sha256(''.join(lines[start-1:end]).encode()).hexdigest() == value['span_sha256'],
            'source_span_changed')
    return path


def validate_problem(question, problem_root, reads=None, documents=None):
    """Check a frozen physics question without interpreting its scientific truth."""
    definitions = json.loads(SCHEMA_PATH.read_text())['$defs']
    check_shape(question, definitions['question'], definitions)
    source_locator(question['original'], reads)
    locators = [question['interpreted'], question['admissible_models']['statement']]
    locators += question['permitted_reconstructions']
    target = question['target']
    locators += [target['subtarget'], target['regime']]
    if target['approximation'] is not None:
        locators.append(target['approximation'])
    require(target['precision'] not in ('approximate','asymptotic') or target['approximation'] is not None,
            'approximation_scope_missing')
    require(question['mode'] != 'fixed_assumption_audit' or not question['additions'],
            'fixed_audit_added_premise')
    assumptions = question['source_assumptions'] + question['source_to_target']['structural_premises']
    rows = [(row['assumption_id'], row['dependencies']) for row in assumptions]
    rows += [(row['addition_id'], row['dependencies']) for row in question['additions']]
    ids = {row[0] for row in rows}
    require(len(ids) == len(rows), 'premise_id_collision')
    for identity, dependencies in rows:
        require(set(dependencies) <= ids and identity not in dependencies, 'premise_dependency')
    graph = dict(rows)
    def visit(identity, active, done):
        require(identity not in active, 'circular_premise_support')
        if identity in done:
            return
        for dep in graph[identity]:
            visit(dep, active | {identity}, done)
        done.add(identity)
    done = set()
    for identity in graph:
        visit(identity, set(), done)
    locators += [row['statement'] for row in assumptions]
    for row in question['additions']:
        locators += [row['statement'], row['purpose']]
    for item in locators:
        if documents is None:
            locator(item, problem_root, reads)
        else:
            member = next((d for d in documents if {'path':item['path'], 'sha256':item['sha256']}
                           in [d['entrypoint']] + d['fragments']), None)
            require(member is not None, 'question_document_source_mismatch')
            document_locator(item, {**member, 'problem_root':problem_root}, reads)
    model = question['admissible_models']
    for ref in model['evidence'] + question['source_to_target']['circularity_evidence']:
        reference(ref, reads)
    require(model['state'] == 'unresolved' or bool(model['evidence']), 'model_existence_evidence_missing')
    return question


def validate_outcome(result, question, document, reads=None):
    outcome = result['outcome']
    for item in [outcome['extent']] + outcome['conditions'] + outcome['limitations'] + outcome['continuation']:
        document_locator(item, document, reads)
    for ref in outcome['nonvacuity']['evidence']:
        reference(ref, reads)
    require(outcome['nonvacuity']['state'] == 'unresolved' or outcome['nonvacuity']['evidence'],
            'nonvacuity_evidence_missing')
    kinds = {row['kind'] for row in result['support']}
    if outcome['kind'] == 'verified_derivation':
        require(result['statuses']['argument'] == 'complete_candidate' and 'proof' in kinds,
                'derivation_without_argument')
        require(outcome['nonvacuity']['state'] == 'supported' and
                question['admissible_models']['state'] == 'supported', 'vacuous_derivation')
        if outcome['source_to_target_claim']:
            require(not question['source_to_target']['imports_target_as_premise'] and
                    question['source_to_target']['circularity_evidence'] and
                    all(row['origin'] != 'imported_benchmark' for row in
                        question['source_assumptions'] + question['source_to_target']['structural_premises']),
                    'target_import_is_not_recovery')
    elif outcome['kind'] == 'counterexample_to_entailment':
        require('counterexample' in kinds and outcome['nonvacuity']['state'] == 'supported',
                'counterexample_without_admissible_witness')
    elif outcome['kind'] == 'scoped_obstruction':
        require('proof' in kinds and outcome['conditions'] and outcome['limitations'],
                'obstruction_without_scope_or_argument')
    else:
        require(outcome['limitations'], 'unresolved_search_without_limits')


def _validate_family_v1(manifest_path):
    """Inventory original sources/PDFs; never qualify them by mere existence."""
    path = local_path(ROOT / safe_relative(str(manifest_path)), regular=True)
    value = load_json(path)
    definitions = json.loads(SCHEMA_PATH.read_text())['$defs']
    check_shape(value, definitions['family'], definitions)
    require(value['schema'] == {'path':str(SCHEMA_PATH.relative_to(ROOT)), 'sha256':sha(SCHEMA_PATH)},
            'schema_version_changed')
    require(value['root'] == 'aether-flow-ontology', 'family_root')
    seen, sources, originals, current = set(), set(), set(), 0
    for row in value['documents']:
        require(row['document_id'] not in seen, 'document_id_collision')
        seen.add(row['document_id'])
        require(row['entrypoint']['path'].startswith(value['root'] + '/') and
                row['entrypoint']['path'].endswith('.tex'), 'family_entrypoint')
        canonical_pdf = str(safe_relative(row['pdf_path']))
        source = Path(row['entrypoint']['path'])
        expected_pdf = (source.with_suffix('.pdf') if source.parent == Path(value['root']) else
                        source.parent.parent / 'PDF' / source.with_suffix('.pdf').name)
        require(canonical_pdf == str(expected_pdf), 'family_pdf_path')
        local_path(ROOT / canonical_pdf)  # Future promotion may replace these bytes.
        require(row['original_pdf']['path'] ==
                'Verification/aether-initialization/research-records/original-pdfs/' + row['document_id'] + '.pdf',
                'family_original_pdf_recovery_path')
        require(row['entrypoint']['path'] not in sources and row['original_pdf']['path'] not in originals,
                'family_path_collision')
        sources.add(row['entrypoint']['path']); originals.add(row['original_pdf']['path'])
        source_locator(row['role_source'])
        for item in [row['entrypoint'], row['original_pdf']] + row['fragments'] + row['dependencies']:
            reference(item)
        delivery = row['current_delivery']
        lifecycle = (row['build_status'], row['visual_status'], row['task_status'])
        expected_lifecycle = (
            ('not_built_in_initialization', 'not_reviewed_in_initialization', 'no_target_local_execution_link')
            if delivery is None else
            ('current_compatible_build', 'every_page_reviewed_current', 'linked_target_local_execution'))
        require(lifecycle == expected_lifecycle, 'family_lifecycle_mismatch')
        if delivery is not None:
            require(delivery['document_id'] == row['document_id'], 'family_delivery_document_id')
            record = json.loads(reference(delivery['record']).read_text())
            from historical_records import delivery as historical_delivery
            observed = historical_delivery(delivery)
            require(observed['status'] == 'historical' and
                    {k:observed['record'][k] for k in ('path','sha256')} == delivery['record'],
                    'family_delivery_stale')
            built = next((d for d in record['documents'] if d['id'] == delivery['document_id']), None)
            require(built is not None and all(any(s['path'] == ref['path'] and s['sha256'] == ref['sha256']
                    for s in built['sources']) for ref in [row['entrypoint']] + row['fragments'] + row['dependencies']),
                    'family_delivery_source_binding')
            require(delivery['pdf'] in [{'path':p['path'],'sha256':p['sha256']} for p in built['outputs']],
                    'family_delivery_pdf_binding')
            # A replaced canonical PDF does not change its exact retained predecessor.
            reference(delivery['pdf']); current += 1
    for item in value['shared_dependencies'] + [value['bibliography_evidence'], value['conventions']['shared_preamble']]:
        reference(item)
    corpus = ROOT / value['root']
    actual = {str(p.relative_to(ROOT)) for p in
              [corpus / 'aether_flow_ontology.tex', *sorted((corpus / 'aether_flow_manuscript-sets/TeX').glob('*.tex'))]}
    require(sources == actual, 'family_source_coverage')
    source_locator(value['conventions']['comprehensive_bibliography'])
    source_locator(value['overlap']['source'])
    status = 'valid_historical_family_inventory'
    return {'status':status, 'documents':len(seen), 'current_deliveries':0, 'historical_deliveries':current,
            'scientific_limit':'Source and dependency integrity only; no physics or current-build qualification.'}


def writer_permits(binding, paths):
    """Current cooperative lease check; no canonical owner mutation or write."""
    admitted_scope(binding)
    task = json.loads(local_path(ROOT / safe_relative(binding['task_path']), regular=True).read_text())
    assignment = task['orchestration']['assignments'][binding['assignment']]
    require(bool(assignment['role_reads']), 'writer_role_reads')
    for raw in paths:
        p = str(safe_relative(raw))
        require(not p.startswith(('Tasks/', 'MEMORY/', 'ONTOLOGY/', 'Roles/')),
                'protected_owner_path')
        require(any(p == allowed or p.startswith(allowed.rstrip('/') + '/')
                    for allowed in assignment['fit']['writes']), 'writer_scope')
        local_path(ROOT / p)
    return {'state': 'current_permitted_writer', 'assignment': binding['assignment'],
            'task_revision': task['revision'], 'paths': list(paths)}


def validate_update(previous, current, prior_ref=None):
    if previous is None:
        require(current['update']['previous'] == [], 'unexpected_initial_history')
        return
    require(previous['problem_id'] == current['problem_id'], 'update_identity')
    require(previous['version'] != current['version'], 'update_version_unchanged')
    require(prior_ref is not None and prior_ref in current['update']['previous'],
            'prior_version_not_preserved')
    saved = json.loads(reference(prior_ref).read_text())
    require(saved == previous, 'prior_version_bytes_mismatch')


def dependency_graph(results):
    """Only proof-support edges must be acyclic; conceptual links may cycle."""
    indexed = {x['result_id']: x for x in results}
    require(len(indexed) == len(results), 'result_id_collision')
    graph = {key: [] for key in indexed}
    reverse = {key: [] for key in indexed}
    for result in results:
        for dep in result['dependencies']:
            target = indexed.get(dep['result_id'])
            require(target is not None, 'missing_proof_dependency')
            require(dep['version'] == target['version'] and
                    dep['statement_sha256'] == target['statement']['sha256'],
                    'changed_dependency_version')
            if dep['kind'] == 'proof_support':
                require(target['statuses']['argument'] == 'complete_candidate' and
                        target['lifecycle']['state'] == 'current', 'unsupported_proof_dependency')
                graph[result['result_id']].append(target['result_id'])
                reverse[target['result_id']].append(result['result_id'])
    active, done = set(), set()

    def visit(key):
        require(key not in active, 'circular_proof_support')
        if key in done:
            return
        active.add(key)
        for dependency in graph[key]:
            visit(dependency)
        active.remove(key)
        done.add(key)

    for key in graph:
        visit(key)
    return {'proof_dependencies': graph, 'proof_dependents': reverse}


def status_evidence(statuses, reads=None):
    for dimension in ('scientific_review', 'computation', 'formal', 'editorial', 'visual', 'distribution'):
        row = statuses[dimension]
        for evidence in row['evidence']:
            reference(evidence, reads)
        if row['state'] in ('checked_within_stated_scope', 'passed', 'observed', 'reviewed', 'authorized_release'):
            require(bool(row['evidence']), 'unsupported_status_promotion')
    require(statuses['scientific_review']['independence'] != 'supported' or
            statuses['scientific_review']['evidence'], 'independence_evidence_missing')
    require(statuses['build'] == 'linked_current_delivery' and
            statuses['task'] == 'linked_canonical_owner', 'competing_owner_status')


def related_work(value, documents, definitions, reads):
    check_shape(value, definitions['related_work'], definitions)
    known = {x['document_id'] for x in value['documents']}
    require(known <= set(documents), 'related_unknown_document')
    for row in value['documents']:
        doc = documents[row['document_id']]
        require(row['source'] == doc['entrypoint'], 'related_source_mismatch')
        reference(row['source'], reads)
    for row in value['notation']:
        require(set(row['documents']) <= known, 'notation_document')
        roots = {documents[d]['problem_root'] for d in row['documents']}
        require(any(row['definition']['path'].startswith(r + '/') for r in roots),
                'notation_definition_scope')
        members = [documents[d] for d in row['documents']]
        member = next((d for d in members if
                       {'path':row['definition']['path'], 'sha256':row['definition']['sha256']}
                       in [d['entrypoint']] + d['fragments']), None)
        require(member is not None, 'notation_definition_document')
        document_locator(row['definition'], member, reads)
    forward = {key: [] for key in known}
    reverse = {key: [] for key in known}
    for row in value['links']:
        require(row['from_document'] in known and row['to_document'] in known,
                'related_link_endpoint')
        forward[row['from_document']].append(row['to_document'])
        reverse[row['to_document']].append(row['from_document'])
        for item in row['contribution_locators']:
            member = next((documents[d] for d in (row['from_document'], row['to_document'])
                           if {'path':item['path'], 'sha256':item['sha256']}
                           in [documents[d]['entrypoint']] + documents[d]['fragments']), None)
            require(member is not None, 'contribution_document_scope')
            document_locator(item, member, reads)
    for row in value['bibliography']:
        reference(row, reads)
    for row in value['external_dependencies']:
        require(row['used_as_support'] is False, 'inaccessible_external_support')
        p = local_path(ROOT / safe_relative(row['requested_path']))
        require(not p.exists(), 'external_access_status_changed')
    return {'forward': forward, 'reverse': reverse,
            'external_limits': value['external_dependencies'],
            'bibliography_entries': len(value['bibliography'])}


def _validate_v1(manifest_paths):
    schema = json.loads(SCHEMA_PATH.read_text())
    definitions = schema['$defs']
    all_results, documents, summaries, related = [], {}, [], {}
    for manifest_path in manifest_paths:
        path = local_path(ROOT / safe_relative(str(manifest_path)), regular=True)
        manifest = load_json(path)
        check_shape(manifest, definitions['manifest'], definitions)
        problem_root = 'Research/Problems/' + manifest['problem_id']
        require(manifest['root'] == problem_root and
                path == ROOT / problem_root / 'research-manifest.json', 'manifest_root')
        require(manifest['schema'] == {'path':str(SCHEMA_PATH.relative_to(ROOT)),
                                     'sha256':sha(SCHEMA_PATH)}, 'schema_version_changed')
        owner = manifest['owner']
        scope = retained_scope(owner['binding'], owner['admission'])
        admission = json.loads(reference(owner['admission']).read_text())
        assignment = admission['orchestration']['assignments'][owner['binding']['assignment']]
        require(assignment['baseline'] == owner['baseline'] and
                bool(assignment['role_reads']), 'record_owner_baseline_or_reads')
        reads = assignment['fit']['reads']
        require((ROOT / owner['admission']['path']).is_relative_to(scope), 'admission_scope')
        writer_paths = [str(path.relative_to(ROOT)), manifest['results']['path']]
        require(all(any(p == w or p.startswith(w.rstrip('/') + '/') for w in
                        assignment['fit']['writes']) for p in writer_paths), 'record_writer_scope')
        require(manifest['results']['path'] == problem_root + '/results.json', 'results_root')
        register = json.loads(reference(manifest['results'], reads).read_text())
        check_shape(register, definitions['register'], definitions)
        require((register['problem_id'], register['version']) ==
                (manifest['problem_id'], manifest['version']), 'register_identity_version')
        validate_problem(manifest['question'], problem_root, reads, manifest['documents'])
        for previous in manifest['update']['previous']:
            reference(previous, reads)
        for doc in manifest['documents']:
            require(doc['document_id'] not in documents, 'document_id_collision')
            require(doc['entrypoint']['path'].startswith(problem_root + '/') and
                    doc['entrypoint']['path'].endswith('.tex'), 'document_entrypoint')
            for item in [doc['entrypoint']] + doc['fragments']:
                reference(item, reads)
            delivery = doc['delivery']
            record = json.loads(reference(delivery['record'], reads).read_text())
            delivery_manifest = reference(delivery['manifest'], reads)
            from historical_records import delivery as historical_delivery
            observed = historical_delivery(delivery, reads)
            require(observed['status'] == 'historical', 'document_delivery_not_current')
            require(all(observed['record'][key] == delivery['record'][key]
                        for key in ('path', 'sha256')), 'document_delivery_version_changed')
            built = next((d for d in record['documents']
                          if d['id'] == delivery['document_id']), None)
            require(built is not None and delivery['pdf'] in
                    [{'path':x['path'],'sha256':x['sha256']} for x in built['outputs']],
                    'document_pdf_binding')
            require(all(any(x['path'] == item['path'] and x['sha256'] == item['sha256']
                            for x in built['sources']) for item in [doc['entrypoint']] + doc['fragments']),
                    'document_source_delivery_mismatch')
            reference(delivery['pdf'], reads)
            documents[doc['document_id']] = {**doc, 'problem_root': problem_root}
        task = json.loads(local_path(ROOT / owner['binding']['task_path'], regular=True).read_text())
        for result in register['results']:
            require(result['document_id'] in documents and
                    documents[result['document_id']]['problem_root'] == problem_root,
                    'result_document_owner')
            validate_outcome(result, manifest['question'], documents[result['document_id']], reads)
            for item in [result['statement']] + result['assumptions'] + [s['locator'] for s in result['support']]:
                document_locator(item, documents[result['document_id']], reads)
            for item in result['source']['evidence']:
                reference(item, reads)
            status_evidence(result['statuses'], reads)
            argument = result['statuses']['argument']
            support_kinds = {x['kind'] for x in result['support']}
            require(argument != 'complete_candidate' or 'proof' in support_kinds, 'complete_without_argument')
            require(argument != 'refuted' or 'counterexample' in support_kinds, 'refuted_without_witness')
            require(argument != 'incomplete' or 'gap' in support_kinds, 'incomplete_without_gap')
            lifecycle = result['lifecycle']
            for evidence in lifecycle['evidence'] + lifecycle['supersedes']:
                reference(evidence, reads)
            require(lifecycle['state'] == 'current' or bool(lifecycle['evidence']), 'unsupported_lifecycle')
            all_results.append(result)
            summaries.append({'result_id':result['result_id'], 'statement':result['statement'],
                              'source_origin':result['source']['kind'], 'outcome':result['outcome'],
                              'statuses':result['statuses'], 'build_observation':'historical_pdf', 'formal_observation':'historical_unverified',
                              'task_observation':{'task_id':task['task_id'], 'status':task['status'],
                                                  'revision':task['revision'], 'path':owner['binding']['task_path']},
                              'lifecycle':lifecycle})
        if manifest['related_work'] is not None:
            related[manifest['related_work']['path']] = (manifest['related_work'], reads)
    graph = dependency_graph(all_results)
    maps = {name: related_work(json.loads(reference(ref, reads).read_text()),
                              documents, definitions, reads) for name, (ref, reads) in related.items()}
    return {'status':'valid_historical_source_linked_records', 'results':summaries,
            'documents':len(documents), **graph, 'related_work':maps,
            'scientific_limit':'Exact metadata/source/dependency checks do not certify physical truth or independent review.',
            'owner_limit':'Read-only; no Task, memory, ontology, assignment or distribution mutation.'}



def schema_preflight(spec, definitions=None):
    """Reject unsupported keywords rather than silently ignoring schema policy."""
    supported = {'$schema','title','description','$defs','$ref','type','const','enum',
                 'anyOf','properties','required','additionalProperties','items',
                 'minItems','uniqueItems','minLength','pattern','minimum'}
    require(isinstance(spec, dict) and not set(spec) - supported, 'unsupported_schema_keyword')
    definitions = spec.get('$defs', definitions)
    if '$ref' in spec:
        require(spec['$ref'].startswith('#/$defs/') and
                spec['$ref'].split('/')[-1] in definitions, 'unknown_schema_reference')
    for key in ('$defs','properties'):
        for child in spec.get(key, {}).values():
            schema_preflight(child, definitions)
    for child in spec.get('anyOf', []):
        schema_preflight(child, definitions)
    if 'items' in spec:
        schema_preflight(spec['items'], definitions)


def record_version(value):
    require(isinstance(value, dict), 'unknown_schema_version')
    version = value.get('schema_version')
    require(type(version) is int and version in (1, 2, 3), 'unknown_schema_version')
    return version


def validate_family(manifest_path):
    value = load_json(local_path(ROOT / safe_relative(str(manifest_path)), regular=True))
    version = record_version(value)
    if version == 3:
        if value.get('version') == 'native-family-notation-correction-v1':
            from edition_notation_publication import validate_family as validate_corrected_family
            return validate_corrected_family(manifest_path)
        from edition_records import validate_family as validate_edition_family
        return validate_edition_family(manifest_path)
    if version == 2:
        from records_v2 import validate_family as validate_native_family
        return validate_native_family(manifest_path)
    return _validate_family_v1(manifest_path)


def validate(manifest_paths):
    versions = {record_version(load_json(local_path(ROOT / safe_relative(str(p)), regular=True)))
                for p in manifest_paths}
    require(len(versions) == 1, 'mixed_schema_versions')
    if versions == {3}:
        from edition_records import validate as validate_editions
        return validate_editions(manifest_paths)
    if versions == {2}:
        from records_v2 import validate as validate_native
        return validate_native(manifest_paths)
    return _validate_v1(manifest_paths)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifests', nargs='+', help='Project-relative research-manifest.json paths')
    parser.add_argument('--family', action='store_true', help='Check historical manuscript-family inventory only')
    args = parser.parse_args()
    try:
        result = [validate_family(p) for p in args.manifests] if args.family else validate(args.manifests)
        print(json.dumps(result, ensure_ascii=False))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({'status':'blocked', 'code':str(exc)}))
        return 78


if __name__ == '__main__':
    raise SystemExit(main())
