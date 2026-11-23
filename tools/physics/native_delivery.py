"""Native staged delivery and pure exact-version evidence readers.

Scientific acceptance, all-page observation and canonical publication remain
separate gates of the existing admitted build/promote/publish owner.
"""
from __future__ import annotations

import copy
import hashlib
import json
import math
import os
from pathlib import Path
import re
import stat
import time
import uuid
from contextvars import ContextVar
from importlib import import_module
from importlib.util import find_spec

from source_records import (task_record, ROOT, require, reference, local_path, load_json, sha,
                            admitted_scope, retained_scope, task_provider, safe_relative)
import records_v2 as records
from validate_delivery import load_manifest

IMPLEMENTATION = ('tools/physics/build.py', 'tools/physics/native_delivery.py',
                  'tools/physics/native_pdf.py', 'tools/physics/run_confined.py',
                  'tools/physics/validate_delivery.py', 'tools/physics/source_records.py',
                  'tools/physics/records_v2.py', 'tools/physics/schema/artifact-manifest-v2.json',
                  'tools/physics/schema/native-delivery-v1.json')
CHECKPOINTS = ('saved_checkpoint', 'candidate_submission', 'review_handoff', 'final_delivery')
NON_RENDER = {'formal_evidence', 'correspondence', 'font'}
LABEL_EXPRESSION = 'json("/query-labels.json").map(name => (label: name, matches: query(label(name)).len()))'
ACCEPTANCE_STACK = ContextVar('delivery_acceptance_stack', default=())
_CHECKED_LABELS = ContextVar('delivery_checked_labels', default=None)
_REVIEW_WORK = ('Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/'
                'work/G6-RESEARCH-RECORDS-WORKER/')
_RETAINED_REVIEW = {
    'path': _REVIEW_WORK+'companion-delivery/editions/5c6ac07f576a416d8537c28abebc9113/accepted.json',
    'sha256': '1aa497657beaf58a341351405addc647a265e4349da83cf8b1ab0cee986f4ec3',
}
_RETAINED_REVIEW_MANIFEST = {
    'path': _REVIEW_WORK+'companion-artifact-manifest-v2-r2.json',
    'sha256': 'f736c62a10eebbda3034b4f330e02df8fcb41388147733a68e679b66538d96e3',
}
_FAMILY_WORK = ('Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/'
                'work/G6-FAMILY-DELIVERY-WORKER/')
_FAMILY_EDITION = _FAMILY_WORK + 'notation-corrected-delivery/'
_RETAINED_FAMILY = {
    'path': _FAMILY_EDITION + 'editions/9ccec5b0dfac406baae629b1d5855334/accepted.json',
    'sha256': 'a487d655c7fbd4344341e18eee2a9047724bcc37f421ef979ccb688fa4108fc5',
}
_RETAINED_FAMILY_MANIFEST = {
    'path': _FAMILY_WORK + 'continuations/notation-selective-rebuild/artifact-manifest.json',
    'sha256': '3b082c8ef6ab288b5e86fec2c621ce65287b45bf57f935f864b1ffef0058072d',
}
_RETAINED_FAMILY_PUBLICATION = {
    'path': _FAMILY_EDITION + 'publications/5c047709d9fb9183b3d2b5ef80345a068d80eee6ba3e6a88c3053cffac567b75/'
                              'journal-0021.json',
    'sha256': '6722acc90087c22f4a874c2c5e5b817d001877fb468e9c2f3f2a57af0567620a',
}


def ref(path):
    p = local_path(path, regular=True)
    return {'path': str(p.relative_to(ROOT)), 'sha256': sha(p)}


def closed(value, keys, code):
    require(isinstance(value, dict) and set(value) == set(keys.split()), code)


def encoded(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False) + '\n').encode()


def durable(path, data, *, replace=False, maximum=250000):
    path = local_path(path)
    require(len(data) <= maximum, 'delivery_record_bound')
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_NOFOLLOW | (os.O_TRUNC if replace else os.O_EXCL), 0o600)
    with os.fdopen(fd, 'wb') as out:
        out.write(data); out.flush(); os.fsync(out.fileno())
    fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try: os.fsync(fd)
    finally: os.close(fd)
    return ref(path)


def save(path, value):
    return durable(path, encoded(value))


def atomic(path, value):
    path = local_path(path)
    if path.exists(): local_path(path, regular=True)
    tmp = path.with_name(path.name + '.' + uuid.uuid4().hex + '.tmp')
    save(tmp, value); os.replace(tmp, path)
    fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try: os.fsync(fd)
    finally: os.close(fd)
    return ref(path)


def snapshot(binding, destination):
    provider = task_provider(); folder = ROOT / Path(binding['task_path']).parent
    task, text = provider.read_task_json(folder)
    capacity = provider.state_capacity(task, folder)
    require(not provider.validate_state_shape(task, folder, text), 'delivery_admission_shape')
    return durable(destination, text.encode(), maximum=capacity)


def _runtime_record(runtime_ref):
    value = load_json(reference(runtime_ref))
    closed(value, 'schema_version kind native_profile native_qualification pdf_profile pdf_qualification', 'delivery_runtime_shape')
    require(type(value['schema_version']) is int and value['schema_version'] == 1 and value['kind'] == 'native_delivery_runtime', 'delivery_runtime_version')
    return value


def runtime(runtime_ref, *, binding=None):
    from run_confined import native_profile, native_inventory, validate_native_qualification
    import native_pdf
    value = _runtime_record(runtime_ref)
    native_inventory(native_profile(value['native_profile']))
    validate_native_qualification(value['native_qualification'], value['native_profile'], consumer=binding)
    native_pdf.profile(value['pdf_profile'])
    native_pdf.qualification(value['pdf_qualification'], value['pdf_profile'], consumer=binding)
    return value


def prepare_runtime(path, binding, native_profile, native_qualification, pdf_profile, pdf_qualification):
    scope = admitted_scope(binding)
    task = task_record(binding)
    grants = task['orchestration']['assignments'][binding['assignment']]['fit']['writes']
    p = local_path(path); name = str(p.relative_to(ROOT))
    require(p.is_relative_to(ROOT / 'control_records/physics/native-delivery-profiles') and
            any(name == w or name.startswith(w.rstrip('/') + '/') for w in grants), 'delivery_runtime_grant')
    value = {'schema_version': 1, 'kind': 'native_delivery_runtime', 'native_profile': native_profile,
             'native_qualification': native_qualification, 'pdf_profile': pdf_profile, 'pdf_qualification': pdf_qualification}
    # Qualified reads are pure; the qualification producer need not be an eligible consumer.
    r = save(p, value); runtime(r)
    return r


def _shape(value, name):
    from validate_research import schema_preflight, check_shape
    s = load_json(ROOT / 'tools/physics/schema/native-delivery-v1.json')
    schema_preflight(s); check_shape(value, s['$defs'][name], s['$defs'])
    return value


def label_inventory(composition_ref):
    c = records.composition(composition_ref)
    value = _shape(load_json(reference(c['label_inventory'])), 'label_inventory')
    require(value['document_id'] == c['document_id'], 'label_inventory_document')
    names = set()
    for row in value['labels']:
        name = row['label']
        require(re.fullmatch(r'[A-Za-z][A-Za-z0-9_.:-]{0,199}', name) and name not in names, 'label_inventory_collision')
        names.add(name); records.span(row['span'])
        require(row['span']['source'] in [c['entrypoint'], *c['includes']], 'label_inventory_source')
    return value


def query_result(stdout, inventory):
    value = json.loads(stdout)
    expected = [r['label'] for r in inventory['labels']]
    require(isinstance(value, list) and len(value) == len(expected), 'rendered_label_coverage')
    for row, name in zip(value, expected):
        closed(row, 'label matches', 'rendered_label_shape')
        require(row['label'] == name and type(row['matches']) is int and row['matches'] == 1, 'rendered_label_not_unique')
    return value


def unchanged_document(document, declaration):
    return document.get('document_contract') == declaration and all(
        sha(local_path(ROOT / row['path'], regular=True)) == row['sha256'] for row in document['sources'])


def _record(path):
    value = load_json(local_path(path, regular=True))
    if value.get('kind') == 'native_delivery_failure':
        closed(value, 'schema_version kind state owner manifest context runs documents code', 'delivery_failure_shape')
        require(type(value['schema_version']) is int and value['schema_version'] == 1 and value['state'] == 'failed', 'delivery_failure_version')
        context = reference(value['context'])
        require(context.parent == Path(path).parent, 'delivery_failure_context')
        original = _shape(load_json(context), 'record')
        require(original['owner'] == value['owner'] and original['manifest'] == value['manifest'], 'delivery_failure_binding')
        value = dict(original, documents=value['documents'])
    value = _shape(value, 'record')
    scope = retained_scope(value['owner'], value['owner_admission'])
    require(local_path(path).is_relative_to(scope), 'delivery_record_scope')
    require(value['implementation'] == [ref(ROOT / p) for p in IMPLEMENTATION], 'delivery_implementation_changed')
    return value, scope


def _detail(summary):
    value = _shape(load_json(reference(summary['detail'])), 'document')
    require(summary == {k: value[k] for k in ('id', 'sources', 'outputs', 'page_count', 'page_previews')} | {'detail': summary['detail']}, 'document_summary_changed')
    return value


def _native_run(run_ref, selected, scope):
    from run_confined import native_observation_context
    row = load_json(reference(run_ref)); p = native_observation_context(row, selected['native_profile'], scope=scope)
    require(row['qualification'] == selected['native_qualification'] and row['status'] == 'passed' and row['exit_code'] == 0 and
            row['terminal_reaped'] is True and row['descendants_terminal'] is True and not row['descendant_inventory_unknown'] and
            not row['errors'] and not row['remaining_processes'], 'delivery_native_run_failed')
    require(row['elapsed_seconds'] <= p['limits']['total_seconds'] and row['peak_sampled_rss_bytes'] <= p['limits']['observed_rss_bytes'] and
            row['peak_sampled_processes'] <= p['limits']['observed_processes'] and row['peak_sampled_staging_bytes'] <= p['limits']['staging_output_bytes'], 'delivery_native_resource_excess')
    require(not row['stderr'].strip(), 'typst_diagnostics_require_correction')
    return row


def _source_bundle(bundle, declaration, source_root):
    dependencies = [d for d in declaration['dependencies'] if d['role'] not in NON_RENDER]
    require(len(bundle) == len(dependencies), 'staged_source_coverage')
    for row, dep in zip(bundle, dependencies):
        closed(row, 'original staged role', 'staged_source_shape')
        expected = str((source_root / safe_relative(dep['logical_path'])).relative_to(ROOT))
        require(row['original'] == dep['source'] and row['role'] == dep['role'] and
                row['staged']['path'] == expected, 'staged_source_declaration_binding')
        require(reference(row['staged']).read_bytes() == reference(row['original']).read_bytes(), 'staged_source_changed')
    return [r['staged'] for r in bundle]


def _document_layout(summary, d):
    detail = reference(summary['detail']); job = detail.parent
    require(detail.name == 'document.json' and job.name == d['id'] and job.parent.name == 'documents', 'document_job_layout')
    source = job.parent.parent / 'sources' / d['id']
    expected = {'compile_run': job / 'compile-run.json', 'query_run': job / 'query-run.json',
                'pdf_run': job / 'pdf-run.json', 'inspection': job / 'pages/inspection.json',
                'dependencies': job / 'dependencies.json'}
    require(len(d['outputs']) == 1 and d['source_root'] == str(source.relative_to(ROOT)) and d['outputs'][0]['path'] ==
            str((job / 'document.pdf').relative_to(ROOT)), 'document_job_layout')
    require(all(d[k]['path'] == str(p.relative_to(ROOT)) for k, p in expected.items()) and
            all(r['path'] == str((job / 'pages' / f'page-{i:04}.png').relative_to(ROOT))
                for i, r in enumerate(d['page_previews'], 1)), 'document_job_layout')
    return job, source


def _inspect_document(summary, declaration, selected, scope, limits):
    import native_pdf
    d = _detail(summary)
    job, source_root = _document_layout(summary, d)
    require(unchanged_document(d, declaration) and d['id'] == declaration['id'] and
            d['sources'] == [x['source'] for x in declaration['dependencies']], 'delivery_document_changed')
    for r in [*d['outputs'], *d['page_previews']]:
        require(reference(r).is_relative_to(scope), 'delivery_output_scope')
    require(d['page_count'] >= 1 and len(d['page_previews']) == d['page_count'], 'delivery_page_coverage')
    compile_run = _native_run(d['compile_run'], selected, scope)
    query_run = _native_run(d['query_run'], selected, scope)
    require(compile_run['tool'] == query_run['tool'] == 'typst', 'delivery_tool')
    require(compile_run['staging'] == str(job.relative_to(ROOT)) and query_run['staging'] ==
            str((job / 'query').relative_to(ROOT)) and compile_run['cwd'] == query_run['cwd'] ==
            str(source_root.relative_to(ROOT)), 'document_native_job_binding')
    require(source_root.is_relative_to(scope) and source_root != scope, 'staged_source_owner')
    expected_inputs = _source_bundle(d['source_bundle'], declaration, source_root)
    require(compile_run['inputs'] == expected_inputs, 'compile_input_binding')
    require(compile_run['requested_arguments'] == ['compile', '--root', str(source_root), '--creation-timestamp', '1791590400', '--deps',
            str(ROOT / d['dependencies']['path']), str(source_root / declaration['entrypoint']), str(ROOT / d['outputs'][0]['path'])], 'compile_request_binding')
    deps = load_json(reference(d['dependencies'])); closed(deps, 'inputs outputs', 'typst_dependency_shape')
    observed = [local_path(p if Path(p).is_absolute() else source_root / p, regular=True) for p in deps['inputs']]
    allowed = {reference(r) for r in expected_inputs}
    require(len(observed) == len(set(observed)) and set(observed) <= allowed and
            deps['outputs'] == [str(ROOT / d['outputs'][0]['path'])], 'typst_dependency_closure')
    needed = {reference(r['staged']) for r in d['source_bundle'] if r['role'] in ('source', 'include', 'template', 'bibliography', 'figure', 'package')}
    require(needed <= set(observed), 'typst_declared_input_not_observed')
    inv = label_inventory(declaration['composition'])
    query_data = source_root / 'query-labels.json'
    require(load_json(query_data) == [r['label'] for r in inv['labels']], 'query_label_input')
    require(query_run['inputs'] == expected_inputs + [ref(query_data)] and query_run['requested_arguments'] ==
            ['eval', '--root', str(source_root), '--creation-timestamp', '1791590400', '--in',
             str(source_root / declaration['entrypoint']), LABEL_EXPRESSION], 'query_request_binding')
    query_result(query_run['stdout'], inv)
    pdf_run = load_json(reference(d['pdf_run'])); native_pdf.observation(pdf_run, selected['pdf_profile'], scope=scope)
    require(pdf_run['qualification'] == selected['pdf_qualification'] and pdf_run['status'] == 'passed' and
            pdf_run['staging'] == pdf_run['cwd'] == str((job / 'pages').relative_to(ROOT)) and
            pdf_run['request'] == {'operation': 'inspect', 'pdf': str(ROOT / d['outputs'][0]['path']), 'protected_read': '', 'protected_write': ''} and
            pdf_run['inputs'] == [d['outputs'][0]], 'pdf_run_binding')
    info = native_pdf.inspect_result(ROOT / pdf_run['staging'], pdf_run)
    require(ref(ROOT / pdf_run['staging'] / 'inspection.json') == d['inspection'] and info['page_count'] == d['page_count'] and
            [ref(ROOT / pdf_run['staging'] / r['file']) for r in info['pages']] == d['page_previews'], 'pdf_page_binding')
    require(not info['metadata'].get('author'), 'pdf_author_metadata')
    for row in (compile_run, query_run, pdf_run): _run_limits(row, limits)
    _document_duration(d['elapsed_milliseconds'], (compile_run, query_run, pdf_run), limits)
    return d


def _accounting(record, m, staging):
    require(record['accounting']['limit'] == m['limits']['staging_output_bytes'] and
            record['accounting']['external_metadata'] == [m['runtime_profile'], *[ref(ROOT / p) for p in IMPLEMENTATION]], 'accounting_manifest_binding')
    outside = {str(reference(s['detail']).parent.relative_to(ROOT)) for s in record['documents']
               if not reference(s['detail']).is_relative_to(staging)}
    roots = [r['root'] for r in record['accounting']['reused_jobs']]
    require(len(roots) == len(set(roots)) and outside == set(roots), 'reuse_accounting_coverage')


def _inspect(path, *, checkpoint='saved_checkpoint', reviewed=True, science=True):
    require(checkpoint in CHECKPOINTS, 'delivery_checkpoint')
    record_ref = ref(path)
    record, scope = _record(path)
    m, old_scope = load_manifest(reference(record['manifest']), record['owner'], writing=False, admission=record['owner_admission'])
    require(scope == old_scope and record['runtime'] == m['runtime_profile'], 'delivery_owner_or_runtime')
    selected = runtime(record['runtime'])
    require(len(record['documents']) == len(m['documents']) and len({d['id'] for d in record['documents']}) == len(record['documents']), 'delivery_document_coverage')
    import native_pdf
    _limits(m, selected)
    _declared_context(m, selected)
    for summary, declaration in zip(record['documents'], m['documents']):
        _inspect_document(summary, declaration, selected, scope, m['limits'])
    staging = local_path(ROOT / record['staging_root'])
    require(staging.is_relative_to(scope) and staging != scope, 'record_staging_scope')
    _accounting(record, m, staging)
    for reused in record['accounting']['reused_jobs']:
        old, old_scope = _record(reference(reused['record']))
        require(old_scope == scope and old['owner'] == record['owner'] and old['owner_admission'] == reused['admission'] and
                old['layout_review'] == reused['review'] and any(s in old['documents'] and
                str(reference(s['detail']).parent.relative_to(ROOT)) == reused['root'] for s in record['documents']), 'reuse_provenance')
    metadata = [ref(path), *record['accounting']['external_metadata']]
    for key in ('candidate', 'layout_review', 'prior_record'):
        if record[key]: metadata.append(record[key])
    _budget(staging, reference(record['manifest']), record['accounting']['limit'], extra=metadata,
            reused=record['accounting']['reused_jobs'])
    if reviewed:
        require(record['state'] == 'accepted' and record['candidate'] and record['layout_review'], 'delivery_review_pending')
        candidate, _ = _record(reference(record['candidate']))
        require(candidate['state'] == 'pending_review' and candidate['documents'] == record['documents'] and
                candidate['manifest'] == record['manifest'] and candidate['owner'] == record['owner'], 'accepted_candidate_binding')
        validate_review(candidate, load_json(reference(record['layout_review'])), record['candidate'])
    reference(record_ref)
    reference(record['manifest'])
    if science:
        _inspect_acceptance(record_ref, record, m)
    return record, m, scope


def _inspect_acceptance(record_ref, record, manifest):
    # The caller completed ordinary runtime, manifest, document/run, label
    # query, page and staging checks for this precise version right here.
    token = _CHECKED_LABELS.set((record_ref, record['manifest'], record, manifest))
    try:
        checks = records._FormalReadRequirements()
        for declaration in manifest['documents']:
            if declaration['channel'] == 'accepted_result':
                _checked_accepted_document(declaration, record_ref, record['manifest'], checks=checks)
        checks.validate()
        reference(record_ref)
        reference(record['manifest'])
    finally:
        _CHECKED_LABELS.reset(token)


def validate_review(record, review, candidate_ref):
    _shape(review, 'layout_review')
    require(review['candidate'] == candidate_ref and len(review['documents']) == len(record['documents']), 'layout_review_binding')
    require(review['reviewer'].strip() and review['method'].strip(), 'layout_review_attribution')
    for d, r in zip(record['documents'], review['documents']):
        require(r['id'] == d['id'] and r['pdf'] == d['outputs'][0] and r['pages'] == d['page_previews'] and
                r['pages_inspected'] == list(range(1, d['page_count'] + 1)) and r['context_sufficient'] is True and
                r['material_clipping'] is False and r['findings'].strip(), 'layout_review_incomplete')
    return True


def validate_labels(composition_ref, locators, delivery):
    records.shape(delivery, 'delivery')
    exact = reference(delivery['record'])
    selected = _CHECKED_LABELS.get()
    joined = selected is not None and (delivery['record'], delivery['manifest']) == selected[:2]
    if joined:
        reference(delivery['manifest'])
        record, m = selected[2:]
    else:
        record, m, _ = _inspect(exact, reviewed=False, science=False)
    require(record['manifest'] == delivery['manifest'], 'label_delivery_manifest')
    d = next((d for d in m['documents'] if d['id'] == delivery['document_id']), None)
    require(d and d['composition'] == composition_ref, 'label_delivery_composition')
    summary = next(x for x in record['documents'] if x['id'] == d['id'])
    require(summary['outputs'][0] == delivery['pdf'], 'label_delivery_pdf')
    reference(delivery['pdf'])
    inventory = label_inventory(composition_ref)
    if joined:
        detail = _detail(summary)
        query = load_json(reference(detail['query_run']))
        query_input = query['inputs'][-1]
        _, source_root = _document_layout(summary, detail)
        require(reference(query_input) == source_root / 'query-labels.json' and
                load_json(reference(query_input)) == [row['label'] for row in inventory['labels']],
                'query_label_input')
        query_result(query['stdout'], inventory)
    for loc in locators:
        records.locator(loc, document={'document_id': d['id'], 'composition': composition_ref})
        require(loc['kind'] == 'typst_label' and any(r['label'] == loc['label'] and r['span'] == loc['span'] for r in inventory['labels']), 'label_source_inventory')
    return {'status': 'current', 'composition': composition_ref, 'scope': 'Exact stored native query and source association, not scientific acceptance.'}


def accepted_document(d, record_ref, manifest_ref):
    """Review exact lower-level registers; never require a cyclic final manifest."""
    return _checked_accepted_document(d, record_ref, manifest_ref)


def _checked_accepted_document(d, record_ref, manifest_ref, *, checks=None):
    identity = (record_ref['path'], d['id'])
    require(identity not in ACCEPTANCE_STACK.get(), 'circular_delivery_acceptance')
    token = ACCEPTANCE_STACK.set((*ACCEPTANCE_STACK.get(), identity))
    try:
        return _accepted_document(d, record_ref, manifest_ref, checks=checks)
    finally:
        ACCEPTANCE_STACK.reset(token)


def _research_document(declaration, delivery):
    c = records.composition(declaration['composition'])
    return {'document_id': declaration['id'], 'entrypoint': c['entrypoint'],
            'fragments': c['includes'], 'composition': declaration['composition'], 'formal_evidence': declaration['formal_evidence'],
            'correspondence': declaration['correspondence_refs'], 'channel': declaration['channel'], 'delivery': delivery}


def _accepted_document(d, record_ref, manifest_ref, *, checks=None):
    contexts = []
    for dep in d['dependencies']:
        if dep['role'] != 'formal_evidence' or not dep['source']['path'].endswith('.json'): continue
        value = load_json(reference(dep['source']))
        if isinstance(value, dict) and value.get('kind') == 'native_delivery_acceptance': contexts.append(_shape(value, 'acceptance_context'))
    require(len(contexts) == 1, 'publication_acceptance_context_required')
    context = contexts[0]; records.exact_refs(context)
    declared = {records.identity(row['source']) for row in d['dependencies']}
    require(all(records.identity(r) in declared for problem in context['problems'] for r in
                (problem['question'], problem['register'])), 'acceptance_context_dependency_coverage')
    record, _ = _record(reference(record_ref)); manifest = load_json(reference(manifest_ref))
    documents = {}
    for document in context['support_documents']:
        records.shape(document, 'document'); records.exact_refs(document)
        require(document['document_id'] not in documents and document['delivery'] is not None and
                document['channel'] == 'accepted_result', 'publication_support_document')
        records.current_delivery(document['delivery'], [document['entrypoint'], *document['fragments']])
        prior_manifest = load_json(reference(document['delivery']['manifest']))
        prior = next((d for d in prior_manifest['documents'] if d['id'] == document['document_id']), None)
        require(prior is not None and document == _research_document(prior, document['delivery']), 'publication_support_document_binding')
        documents[document['document_id']] = document
    for declaration in manifest['documents']:
        require(declaration['id'] not in documents, 'publication_support_document_collision')
        summary = next(x for x in record['documents'] if x['id'] == declaration['id'])
        documents[declaration['id']] = _research_document(declaration,
            {'manifest': manifest_ref, 'record': record_ref, 'document_id': declaration['id'], 'pdf': summary['outputs'][0]})
    indexed, questions, problems = {}, {}, set()
    for problem in context['problems']:
        require(problem['problem_id'] not in problems, 'publication_problem_collision'); problems.add(problem['problem_id'])
        q = records.question(load_json(reference(problem['question'])), documents=list(documents.values()))
        register = records.leaf(problem['register'], 'register'); records.exact_refs(register)
        require(register['problem_id'] == problem['problem_id'], 'publication_register_problem')
        for result in register['results']:
            require(result['result_id'] not in indexed and result['document_id'] in documents, 'publication_result_collision_or_document')
            if result['statement']['kind'] == 'lean_declaration':
                frozen = records.target(result['statement']['target'])
                require((frozen['problem_id'], frozen['problem_version']) == (problem['problem_id'], register['version']), 'formal_problem_version')
            indexed[result['result_id']] = result; questions[result['result_id']] = q
    require(problems == set(d['problem_refs']), 'publication_problem_coverage')
    current = {k: r for k, r in indexed.items() if r['document_id'] == d['id']}
    require(set(d['result_refs']) == set(current) and current, 'publication_result_register_coverage')
    for identity, result in indexed.items():
        records._result(result, questions[identity], documents[result['document_id']], checks=checks)
    records.dependency_graph(list(indexed.values()))
    document = documents[d['id']]
    covered = set()
    for r in d['correspondence_refs']:
        ids = records._correspondence(r, document, indexed, accepted=True, checks=checks)
        require(not ids & covered, 'publication_duplicate_result'); covered.update(ids)
    require(d['correspondence_refs'] and covered == set(current), 'publication_correspondence_coverage')
    return True


def _declared_context(m, selected):
    from run_confined import native_profile
    n = native_profile(selected['native_profile'])
    prepared = load_json(reference(load_json(reference(n['selection']))['typst']['fonts']))
    fonts = {records.identity({k: row[k] for k in ('path', 'sha256')}) for row in prepared}
    for d in m['documents']:
        c = records.composition(d['composition'])
        require({records.identity(r) for r in c['fonts']} == fonts and
                {records.identity(row['source']) for row in d['dependencies'] if row['role'] == 'font'} == fonts,
                'delivery_font_closure')
    for exclusion in m['excluded']:
        review = _shape(load_json(reference(exclusion['assertion_free_review'])), 'exclusion_review')
        records.owner(review['reviewer'])
        require(review['source'] == exclusion['source'] and review['classification'] == exclusion['classification'] and
                review['assertion_free'] is True and review['evidence'] and review['findings'].strip(), 'exclusion_review_binding')
        records.exact_refs(review)


def freshness(manifest_path, binding, *, checkpoint='saved_checkpoint', record_path=None):
    try:
        manifest_ref = ref(manifest_path)
        m = load_json(reference(manifest_ref)); require(type(m['schema_version']) is int and m['schema_version'] == 2, 'historical_v1_not_current')
        pointer = None
        if record_path is None:
            pointer = load_json(local_path(ROOT / m['delivery_root'] / 'current.json', regular=True))
            closed(pointer, 'state record manifest publication latest_failure', 'delivery_pointer_shape')
            require(pointer['state'] == 'current' and pointer['manifest'] == manifest_ref, 'previous_output_historical')
            record_path = reference(pointer['record'])
        selected_record = ref(record_path)
        if selected_record['path'] == _RETAINED_FAMILY['path']:
            return _historical_family(selected_record, manifest_ref, binding, checkpoint, pointer)
        if selected_record == _RETAINED_REVIEW:
            return _historical_companion_review(selected_record, manifest_ref, binding, checkpoint)
        record, current, scope = _inspect(local_path(record_path, regular=True), checkpoint=checkpoint)
        require(record['owner'] == binding and record['manifest'] == ref(manifest_path), 'delivery_current_binding')
        if pointer and pointer['publication']:
            journal = load_json(reference(pointer['publication'])); require(journal['state'] == 'published', 'publication_incomplete')
            for step in journal['steps']:
                require(step['state'] == 'published', 'publication_incomplete'); reference({'path': step['path'], 'sha256': step['candidate_sha256']})
            reference(journal['family'])
        return {'status': 'current', 'checkpoint': checkpoint, 'record': ref(record_path),
                'scientific_status': 'Independent accepted-result gates; draft layout delivery establishes no proof.'}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return {'status': 'stale_or_blocked', 'checkpoint': checkpoint, 'code': str(exc)}


def _historical_runtime(runtime_ref, implementation):
    """Read predecessor qualification evidence without admitting a producer."""
    from retained_evidence import PRE_CLEANUP_PDF, PRE_CLEANUP_RUNNER
    from run_confined import _validate_qualification
    import native_pdf

    selected = _runtime_record(runtime_ref)
    require(PRE_CLEANUP_RUNNER in implementation and PRE_CLEANUP_PDF in implementation,
            'historical_family_implementation')
    native = _validate_qualification(selected['native_qualification'], selected['native_profile'], PRE_CLEANUP_RUNNER)
    pdf_profile = load_json(reference(selected['pdf_profile']))
    require(pdf_profile['runner'] == PRE_CLEANUP_RUNNER and pdf_profile['adapter'] == PRE_CLEANUP_PDF,
            'historical_pdf_implementation')
    reference(pdf_profile['selection'])
    for shard in records.refs(pdf_profile['runtime']):
        reference(shard)
    q_path = reference(selected['pdf_qualification'])
    q = load_json(q_path)
    closed(q, 'schema_version kind profile owner checks status', 'pdf_qualification_shape')
    require(type(q['schema_version']) is int and q['schema_version'] == 1 and q['kind'] == 'native_pdf_qualification'
            and q['status'] == 'passed' and q['profile'] == selected['pdf_profile'] and q['owner'] == native['owner'],
            'historical_pdf_qualification')
    q_scope = retained_scope(q['owner']['binding'], q['owner']['admission'])
    q_owner = records.owner(q['owner'], writer_paths=[selected['pdf_qualification']['path'], selected['pdf_profile']['path']])
    require(q_path.is_relative_to(q_scope) and 'control_records/physics/native-delivery-profiles' in q_owner['fit']['writes'],
            'historical_pdf_qualification_owner')
    cases = {'boundary': ('boundary', 'passed'), 'timeout': ('sleep', 'timeout'),
             'cancel': ('sleep', 'cancelled'), 'inspect': ('inspect', 'passed')}
    require(q['checks'].keys() == cases.keys(), 'historical_pdf_qualification_coverage')
    for name, case in cases.items():
        path = reference(q['checks'][name])
        row = load_json(path)
        require(path.is_relative_to(q_scope) and (row['request']['operation'], row['status']) == case,
                'historical_pdf_qualification_case')
        _historical_pdf_observation(row, selected['pdf_profile'], pdf_profile, q_scope, qualification=None)
        if name == 'boundary':
            require(json.loads(row['stdout']) == {'read': True, 'write': True, 'network': True,
                                                  'hardlink': True, 'allowed': True}, 'pdf_boundary_evidence')
        if name == 'inspect':
            native_pdf.inspect_result(ROOT / row['staging'], row)
    return selected, pdf_profile


def _historical_pdf_observation(row, profile_ref, profile, scope, *, qualification):
    import native_pdf

    closed(row, ' '.join(native_pdf.RUN_KEYS), 'pdf_run_shape')
    stage = local_path(ROOT / row['staging'])
    cwd = local_path(ROOT / row['cwd'])
    require(type(row['schema_version']) is int and row['schema_version'] == 1 and row['kind'] == 'native_pdf_run'
            and row['profile'] == profile_ref and row['qualification'] == qualification
            and row['limits'] == profile['limits'] and stage.is_relative_to(scope) and stage != scope
            and cwd.is_relative_to(scope) and row['owner_scope'] == str(scope.relative_to(ROOT)),
            'historical_pdf_run_binding')
    command, env, policy = native_pdf.context(profile, row['request'], row['inputs'], stage, cwd)
    require(row['argv'] == command[3:] and row['environment'] == env and row['policy'] == policy
            and row['policy_sha256'] == hashlib.sha256(policy.encode()).hexdigest()
            and row['terminal_reaped'] is True and row['descendants_terminal'] is True
            and row['descendant_inventory_unknown'] is False and not row['errors'] and not row['remaining_processes']
            and (row['exit_code'] == 0 if row['status'] == 'passed' else row['exit_code'] != 0 and row['killed']),
            'historical_pdf_observation')


def _historical_family_document(summary, declaration, selected, pdf_profile, scope):
    import native_pdf
    from retained_evidence import PRE_CLEANUP_RUNNER
    from run_confined import _observation_context

    d = _detail(summary)
    job, source_root = _document_layout(summary, d)
    require(d['id'] == declaration['id'] and d['document_contract'] == declaration
            and d['sources'] == [dependency['source'] for dependency in declaration['dependencies']],
            'historical_family_document')
    for r in (*d['outputs'], *d['page_previews'], summary['detail'], d['dependencies'], d['inspection']):
        require(reference(r).is_relative_to(scope), 'delivery_output_scope')
    staged = _source_bundle(d['source_bundle'], declaration, source_root)
    for run_name in ('compile_run', 'query_run'):
        path = reference(d[run_name])
        row = load_json(path)
        _observation_context(row, selected['native_profile'], PRE_CLEANUP_RUNNER, scope=scope)
        require(path.is_relative_to(scope) and row['tool'] == 'typst'
                and row['qualification'] == selected['native_qualification'] and row['status'] == 'passed'
                and row['exit_code'] == 0 and row['terminal_reaped'] is True and row['descendants_terminal'] is True
                and row['descendant_inventory_unknown'] is False and not row['errors'] and not row['remaining_processes']
                and (row['inputs'] == staged if run_name == 'compile_run' else row['inputs'][:-1] == staged),
                'historical_family_typst_run')
    pdf_run = load_json(reference(d['pdf_run']))
    _historical_pdf_observation(pdf_run, selected['pdf_profile'], pdf_profile, scope,
                                qualification=selected['pdf_qualification'])
    require(pdf_run['status'] == 'passed' and pdf_run['staging'] == pdf_run['cwd'] == str((job / 'pages').relative_to(ROOT))
            and pdf_run['request'] == {'operation': 'inspect', 'pdf': str(ROOT / d['outputs'][0]['path']),
                                       'protected_read': '', 'protected_write': ''}
            and pdf_run['inputs'] == d['outputs'], 'pdf_run_binding')
    inspection = native_pdf.inspect_result(job / 'pages', pdf_run)
    require(inspection['page_count'] == d['page_count'] and
            [{'path': str((job / 'pages' / row['file']).relative_to(ROOT)), 'sha256': row['sha256']}
             for row in inspection['pages']] == d['page_previews'], 'pdf_page_binding')


def _historical_family_reuse(record, manifest, scope):
    accounting = record['accounting']
    staging = local_path(ROOT / record['staging_root'])
    require(staging != scope and staging.is_relative_to(scope)
            and accounting['limit'] == manifest['limits']['staging_output_bytes']
            and accounting['external_metadata'] == [record['runtime'], *record['implementation']],
            'historical_family_accounting')
    previous_path = reference(record['prior_record'])
    previous = _shape(load_json(previous_path), 'record')
    require(previous_path.is_relative_to(scope) and previous['state'] == 'accepted'
            and all(previous[k] == record[k] for k in ('owner', 'runtime', 'implementation'))
            and retained_scope(previous['owner'], previous['owner_admission']) == scope,
            'historic_reuse_origin')
    reused = {row['root']: row for row in accounting['reused_jobs']}
    jobs = {reference(d['detail']).parent: d for d in record['documents']}
    outside = {str(path.relative_to(ROOT)): d for path, d in jobs.items() if not path.is_relative_to(staging)}
    require(len(reused) == len(accounting['reused_jobs']) and reused.keys() == outside.keys(),
            'reuse_accounting_coverage')
    for root, summary in outside.items():
        row = reused[root]
        require(row['record'] == record['prior_record'] and row['admission'] == previous['owner_admission']
                and row['review'] == previous['layout_review'] and summary in previous['documents'],
                'reuse_provenance')
    candidate = _shape(load_json(reference(previous['candidate'])), 'record')
    require(candidate['state'] == 'pending_review' and candidate['documents'] == previous['documents'],
            'historical_family_candidate')
    validate_review(candidate, load_json(reference(previous['layout_review'])), previous['candidate'])


def _historical_family(record_ref, manifest_ref, binding, checkpoint, pointer):
    from retained_evidence import PRE_CLEANUP_PDF, PRE_CLEANUP_RUNNER, retained_source

    require(record_ref == _RETAINED_FAMILY and manifest_ref == _RETAINED_FAMILY_MANIFEST,
            'historical_family_selection')
    require(checkpoint in CHECKPOINTS, 'delivery_checkpoint')
    path = reference(record_ref)
    record = _shape(load_json(path), 'record')
    manifest_path = reference(manifest_ref)
    m = records.shape(load_json(manifest_path), 'artifact_manifest', artifact=True)
    require(record['state'] == 'accepted' and record['owner'] == m['owner'] == binding
            and record['manifest'] == manifest_ref and record['runtime'] == m['runtime_profile'],
            'historical_family_binding')
    scope = retained_scope(binding, record['owner_admission'])
    require(all(p.is_relative_to(scope) for p in (path, manifest_path)), 'historical_family_owner')
    for item in record['implementation']:
        retained_source(item)
    for item in records.refs(m):
        reference(item)
    selected, pdf_profile = _historical_runtime(record['runtime'], record['implementation'])
    candidate_path = reference(record['candidate'])
    candidate = _shape(load_json(candidate_path), 'record')
    layout = reference(record['layout_review'])
    require(candidate_path.is_relative_to(scope) and layout.is_relative_to(scope)
            and candidate['state'] == 'pending_review'
            and all(candidate[k] == record[k] for k in
                    ('documents', 'manifest', 'owner', 'owner_admission', 'runtime', 'implementation',
                     'staging_root', 'accounting', 'prior_record')),
            'historical_family_candidate')
    validate_review(candidate, load_json(layout), record['candidate'])
    require(len(record['documents']) == len(m['documents']) == 9, 'historical_family_coverage')
    _historical_family_reuse(record, m, scope)
    for summary, declaration in zip(record['documents'], m['documents'], strict=True):
        _historical_family_document(summary, declaration, selected, pdf_profile, scope)
    _historical_family_publication(record_ref, record, m, scope, pointer)
    reference(record_ref)
    reference(manifest_ref)
    return {'status': 'historical', 'checkpoint': checkpoint, 'record': record_ref,
            'code': 'retained_family_delivery_profile', 'documents': len(record['documents']),
            'reviewed_pages': sum(d['page_count'] for d in record['documents']),
            'runner': PRE_CLEANUP_RUNNER, 'pdf_adapter': PRE_CLEANUP_PDF,
            'current_qualification': False, 'write_lease': False}


def _historical_family_publication(record_ref, record, manifest, scope, pointer):
    journal = load_json(reference(_RETAINED_FAMILY_PUBLICATION))
    require(journal['state'] == 'published' and journal['owner'] == record['owner'] and journal['record'] == record_ref,
            'historical_family_publication')
    request_path = reference(journal['request'])
    request = _shape(load_json(request_path), 'publication_request')
    require(request_path.is_relative_to(scope) and request['record'] == record_ref and request['manifest'] == record['manifest']
            and journal['family'] == {'path': request['family_path'], 'sha256': request['family_candidate']['sha256']},
            'historical_family_publication_binding')
    _family_candidate(request, record, manifest, scope)
    published = {step['path']: step['candidate_sha256'] for step in journal['steps'] if step['state'] == 'published'}
    require(len(journal['steps']) == len(published) == 9 and published ==
            {step['path']: step['candidate_sha256'] for step in request['destinations']},
            'historical_family_publication_coverage')
    for step in journal['steps']:
        reference(step['backup'])
    if pointer is not None:
        require(pointer['record'] == record_ref and pointer['publication'] == _RETAINED_FAMILY_PUBLICATION,
                'historical_family_publication_pointer')
        reference(journal['family'])
        for path, digest in published.items():
            reference({'path': path, 'sha256': digest})


def _historical_companion_review(record_ref, manifest_ref, binding, checkpoint):
    """Reopen the released review-channel predecessor without a live tool lease."""
    require(record_ref == _RETAINED_REVIEW and manifest_ref == _RETAINED_REVIEW_MANIFEST,
            'historical_companion_selection')
    require(checkpoint in CHECKPOINTS, 'delivery_checkpoint')
    stored = reference(record_ref)
    record = _shape(load_json(stored), 'record')
    require(record['owner'] == binding and record['state'] == 'accepted' and record['manifest'] == manifest_ref,
            'historical_companion_owner')
    scope = retained_scope(binding, record['owner_admission'])
    require(stored.is_relative_to(scope), 'historical_companion_owner')
    declarations = records.shape(load_json(reference(manifest_ref)), 'artifact_manifest', artifact=True)
    require(declarations['owner'] == binding and
            [d['id'] for d in declarations['documents']] == [d['id'] for d in record['documents']]
            and len(record['documents']) == 3 and all(d['channel'] == 'research_draft' for d in declarations['documents']),
            'historical_companion_channel')
    selected = reference(record['candidate'])
    candidate = _shape(load_json(selected), 'record')
    require(selected.is_relative_to(scope) and candidate['state'] == 'pending_review'
            and all(candidate[k] == record[k] for k in ('documents', 'manifest', 'owner', 'owner_admission', 'runtime', 'implementation')),
            'historical_companion_candidate')
    layout = reference(record['layout_review'])
    require(layout.is_relative_to(scope), 'historical_companion_review')
    validate_review(candidate, load_json(layout), record['candidate'])
    for summary, declaration in zip(record['documents'], declarations['documents'], strict=True):
        require({records.identity(row) for row in summary['sources']} ==
                {records.identity(row['source']) for row in declaration['dependencies']},
                'historical_companion_sources')
        for item in [*summary['sources'], *summary['outputs'], *summary['page_previews'], summary['detail']]:
            reference(item)
    return {'status': 'historical', 'checkpoint': checkpoint, 'record': record_ref, 'documents': len(record['documents']),
            'code': 'retained_companion_review_profile', 'current_qualification': False, 'write_lease': False}


def _budget(folder, manifest, limit, *, reserve=0, extra=(), reused=(), folders=()):
    from run_confined import scratch_usage
    usage = scratch_usage(folder, entry_limit=10000)
    metadata = {r['path']: r for r in [ref(manifest), *extra]}
    seen = {str(folder)}
    for tree in folders:
        tree = local_path(tree)
        if not tree.is_relative_to(folder) and str(tree) not in seen:
            usage['bytes'] += scratch_usage(tree, entry_limit=10000)['bytes']; seen.add(str(tree))
    for item in reused:
        job = local_path(ROOT / item['root'])
        require(job.parent.name == 'documents', 'reused_job_layout')
        for tree in (job, job.parent.parent / 'sources' / job.name):
            if str(tree) not in seen:
                usage['bytes'] += scratch_usage(tree, entry_limit=10000)['bytes']; seen.add(str(tree))
        for r in [item['admission'], item['record'], *([item['review']] if item['review'] else [])]: metadata[r['path']] = r
    external = sum(reference(r).stat().st_size for r in metadata.values()
                   if not any(reference(r).is_relative_to(Path(tree)) for tree in seen))
    require(usage['bytes'] + external + reserve <= limit, 'complete_retained_staging_budget')
    return {'retained_bytes': usage['bytes'], 'external_metadata_bytes': external, 'reserved_bytes': reserve,
            'total_bytes': usage['bytes'] + external + reserve, 'limit': limit}


def _copy(source, destination, expected, maximum, deadline):
    source = local_path(source, regular=True); destination = local_path(destination)
    require(source.stat().st_size <= maximum, 'source_copy_budget')
    h = hashlib.sha256(); size = 0
    destination.parent.mkdir(parents=True, exist_ok=True)
    inp = os.open(source, os.O_RDONLY | os.O_NOFOLLOW)
    out = os.open(destination, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(inp, 'rb') as stream, os.fdopen(out, 'wb') as target:
        while chunk := stream.read(65536):
            size += len(chunk); require(size <= maximum and time.monotonic() < deadline, 'source_copy_budget_or_timeout')
            target.write(chunk); h.update(chunk)
        target.flush(); os.fsync(target.fileno())
    require(h.hexdigest() == expected, 'source_changed_during_copy')
    _fsync_parent(destination)
    return ref(destination)


def _limits(m, selected):
    from run_confined import native_profile
    import native_pdf
    n = native_profile(selected['native_profile'])['limits']; p = native_pdf.profile(selected['pdf_profile'])['limits']
    bounds = {'total_milliseconds': min(n['total_seconds'], p['total_seconds']) * 1000,
              'memory_bytes': min(n['observed_rss_bytes'], p['observed_rss_bytes']), 'processes': n['observed_processes'],
              'diagnostic_bytes': min(n['diagnostic_bytes'], p['diagnostic_bytes']),
              'staging_output_bytes': min(n['staging_output_bytes'], p['staging_output_bytes'])}
    require(m['limits'] == bounds and all(type(v) is int for v in m['limits'].values()), 'unsupported_delivery_limits')
    return bounds


def _run_limits(row, limits):
    require(row['elapsed_seconds'] <= limits['total_milliseconds'] / 1000 and
            row['peak_sampled_rss_bytes'] <= limits['memory_bytes'] and
            row['peak_sampled_processes'] <= limits['processes'] and
            row['peak_sampled_staging_bytes'] <= limits['staging_output_bytes'] and
            all(len(row[k].encode()) <= limits['diagnostic_bytes'] for k in ('stdout', 'stderr')), 'declared_delivery_limit_exceeded')


def _document_duration(elapsed, runs, limits):
    require(type(elapsed) is int and 0 <= sum(r['elapsed_seconds'] for r in runs) * 1000 <= elapsed <=
            limits['total_milliseconds'], 'document_total_time_limit')


def _reusable_document(prior, declaration, selected, scope, limits):
    old = next((s for s in prior['documents'] if s['id'] == declaration['id']), None) if prior else None
    if old and unchanged_document(_detail(old), declaration):
        _inspect_document(old, declaration, selected, scope, limits)
        return copy.deepcopy(old)
    return None


def _manifest_version(manifest_path, binding, *, allow_v3_read=False):
    from validate_research import record_version

    scope = admitted_scope(binding)
    path = local_path(manifest_path, regular=True)
    own = path.is_relative_to(scope)
    if not own:
        require(allow_v3_read, 'manifest_owner_scope')
        assignment = task_record(binding)['orchestration']['assignments'][binding['assignment']]
        relative = path.relative_to(ROOT).as_posix()
        require(any(relative == read or relative.startswith(read.rstrip('/') + '/')
                    for read in assignment['fit']['reads']), 'manifest_owner_scope')
    version = record_version(load_json(path))
    require(own or version == 3, 'manifest_owner_scope')
    return version


def _edition_delegate(module_name, function):
    """Open only the fixed installed companion with its expected interface."""
    path = local_path(ROOT / 'tools/physics' / (module_name + '.py'))
    require(path.is_file(), 'edition_' + function + '_owner_unavailable')
    local_path(path, regular=True)
    spec = find_spec(module_name)
    require(spec is not None and spec.origin and Path(spec.origin).resolve() == path,
            'edition_delivery_owner_origin')
    module = import_module(module_name)
    require(Path(module.__file__).resolve() == path, 'edition_delivery_owner_origin')
    delegate = getattr(module, function, None)
    require(callable(delegate), 'edition_' + function + '_owner_unavailable')
    return delegate


def edition_freshness(manifest_path, binding, *, checkpoint, record_path=None):
    from edition_delivery import freshness as candidate_freshness

    def review_reader(*args, **kwargs):
        return _edition_delegate('edition_review', 'freshness')(*args, **kwargs)

    def publication_reader(*args, **kwargs):
        return _edition_delegate('edition_publication', 'freshness')(*args, **kwargs)

    return candidate_freshness(manifest_path, binding, checkpoint=checkpoint,
                               record_path=record_path, review_reader=review_reader,
                               publication_reader=publication_reader)


def edition_family_freshness(family_ref, manifest, outcomes):
    companion = ROOT / 'tools/physics/edition_publication.py'
    if not companion.exists():
        return {'status': 'valid_edition_family_inventory', 'schema_version': 3,
                'documents': len(outcomes), 'current_deliveries': 0, 'editions': outcomes,
                'freshness': 'publication_owner_unavailable'}
    return _edition_delegate('edition_publication', 'family_freshness')(family_ref, manifest, outcomes)


def build(manifest_path, binding, *, cancel=None, prior_record_path=None, part_position=None):
    if _manifest_version(manifest_path, binding) == 3:
        from edition_delivery import build_part

        return build_part(manifest_path, binding, cancel=cancel,
                          prior_record_path=prior_record_path, part_position=part_position)
    require(part_position is None, 'historical_delivery_part_position')

    from run_confined import NativeSession
    import native_pdf
    m, scope = load_manifest(manifest_path, binding)
    selected = runtime(m['runtime_profile'], binding=binding); _limits(m, selected)
    _declared_context(m, selected)
    require(len(m['documents']) <= 200, 'document_count')
    require(all(re.fullmatch(r'[a-z][a-z0-9-]{0,63}', d['id']) for d in m['documents']), 'document_identity')
    prior = None
    if prior_record_path:
        prior, prior_scope = _record(local_path(prior_record_path, regular=True))
        require(prior_scope == scope and prior['owner'] == binding and prior['runtime'] == m['runtime_profile'], 'prior_owner_or_runtime')
        if prior['state'] == 'accepted':
            validate_review(prior, load_json(reference(prior['layout_review'])), prior['candidate'])
    delivery = local_path(ROOT / m['delivery_root']); attempt = delivery / 'attempts' / uuid.uuid4().hex
    attempt.mkdir(parents=True)
    admission = snapshot(binding, attempt / 'owner-admission.json')
    record = {'schema_version': 1, 'kind': 'native_delivery', 'state': 'pending_review', 'owner': binding,
              'owner_admission': admission, 'manifest': ref(manifest_path), 'runtime': m['runtime_profile'],
              'implementation': [ref(ROOT / p) for p in IMPLEMENTATION], 'documents': [],
              'staging_root': str(attempt.relative_to(ROOT)),
              'accounting': {'limit': m['limits']['staging_output_bytes'], 'external_metadata': [m['runtime_profile'], *[ref(ROOT / p) for p in IMPLEMENTATION]], 'reused_jobs': []},
              'candidate': None, 'layout_review': None, 'prior_record': ref(prior_record_path) if prior else None}
    save(attempt / 'context.json', record)
    runs = []
    try:
        for d in m['documents']:
            require(cancel is None or not cancel.is_set(), 'delivery_cancelled')
            old = _reusable_document(prior, d, selected, scope, m['limits'])
            if old:
                record['documents'].append(old)
                record['accounting']['reused_jobs'].append({'root': str(reference(old['detail']).parent.relative_to(ROOT)),
                    'admission': prior['owner_admission'], 'record': ref(prior_record_path), 'review': prior['layout_review']})
                _budget(attempt, manifest_path, record['accounting']['limit'], reserve=750000,
                        extra=record['accounting']['external_metadata'], reused=record['accounting']['reused_jobs'])
                continue
            started = time.monotonic(); deadline = started + m['limits']['total_milliseconds'] / 1000
            job = attempt / 'documents' / d['id']; source_root = attempt / 'sources' / d['id']; output = job; pdf_stage = job / 'pages'
            for p in (source_root, output, pdf_stage): p.mkdir(parents=True)
            inventory = label_inventory(d['composition']); bundle = []
            for dep in d['dependencies']:
                if dep['role'] in NON_RENDER: continue
                logical = safe_relative(dep['logical_path']); require(logical.name != 'query-labels.json', 'query_input_collision')
                _budget(attempt, manifest_path, record['accounting']['limit'], reserve=reference(dep['source']).stat().st_size + 750000,
                        extra=record['accounting']['external_metadata'], reused=record['accounting']['reused_jobs'])
                staged = _copy(reference(dep['source']), source_root / logical, dep['source']['sha256'], record['accounting']['limit'], deadline)
                bundle.append({'original': dep['source'], 'staged': staged, 'role': dep['role']})
            inputs = [r['staged'] for r in bundle]
            session = NativeSession(selected['native_profile'], binding=binding, qualification=selected['native_qualification'])
            target = output / 'document.pdf'; deps = output / 'dependencies.json'
            args = ['compile', '--root', str(source_root), '--creation-timestamp', '1791590400', '--deps', str(deps),
                    str(source_root / d['entrypoint']), str(target)]
            row = session.run('typst', args, inputs=inputs, staging=output, cwd=source_root, cancel=cancel,
                              timeout=max(0.001, deadline - time.monotonic()))
            compile_ref = save(job / 'compile-run.json', row); runs.append(compile_ref)
            _run_limits(row, m['limits'])
            _budget(attempt, manifest_path, record['accounting']['limit'], reserve=750000, extra=record['accounting']['external_metadata'], reused=record['accounting']['reused_jobs'])
            require(row['status'] == 'passed' and row['exit_code'] == 0 and not row['stderr'].strip(), 'typst_compile_failed_or_diagnostics')
            for compiled in (target, deps):
                descriptor = os.open(local_path(compiled, regular=True), os.O_RDONLY | os.O_NOFOLLOW)
                try: os.fsync(descriptor)
                finally: os.close(descriptor)
            query_data = save(source_root / 'query-labels.json', [r['label'] for r in inventory['labels']])
            query_stage = job / 'query'; query_stage.mkdir()
            row = session.run('typst', ['eval', '--root', str(source_root), '--creation-timestamp', '1791590400', '--in', str(source_root / d['entrypoint']), LABEL_EXPRESSION],
                              inputs=inputs + [query_data], staging=query_stage, cwd=source_root, cancel=cancel,
                              timeout=max(0.001, deadline - time.monotonic()))
            query_ref = save(job / 'query-run.json', row); runs.append(query_ref)
            _run_limits(row, m['limits'])
            _budget(attempt, manifest_path, record['accounting']['limit'], reserve=750000, extra=record['accounting']['external_metadata'], reused=record['accounting']['reused_jobs'])
            require(row['status'] == 'passed' and row['exit_code'] == 0 and not row['stderr'].strip(), 'typst_query_failed_or_diagnostics')
            query_result(row['stdout'], inventory)
            pdf = ref(target)
            ps = native_pdf.PDFSession(selected['pdf_profile'], binding=binding, qualification_ref=selected['pdf_qualification'])
            row = ps.run({'operation': 'inspect', 'pdf': str(target), 'protected_read': '', 'protected_write': ''},
                         inputs=[pdf], staging=pdf_stage, cancel=cancel, timeout=max(0.001, deadline - time.monotonic()))
            pdf_run = save(job / 'pdf-run.json', row); runs.append(pdf_run)
            _run_limits(row, m['limits'])
            _budget(attempt, manifest_path, record['accounting']['limit'], reserve=750000, extra=record['accounting']['external_metadata'], reused=record['accounting']['reused_jobs'])
            require(row['status'] == 'passed', 'pdf_inspection_failed')
            info = native_pdf.inspect_result(pdf_stage, row)
            require(not info['metadata'].get('author'), 'pdf_author_metadata')
            doc = {'id': d['id'], 'document_contract': d, 'sources': [x['source'] for x in d['dependencies']], 'outputs': [pdf],
                   'page_count': info['page_count'], 'page_previews': [ref(pdf_stage / r['file']) for r in info['pages']],
                   'source_root': str(source_root.relative_to(ROOT)), 'source_bundle': bundle, 'compile_run': compile_ref,
                   'query_run': query_ref, 'pdf_run': pdf_run, 'inspection': ref(pdf_stage / 'inspection.json'), 'dependencies': ref(deps),
                   'elapsed_milliseconds': math.ceil((time.monotonic() - started) * 1000)}
            require(time.monotonic() <= deadline, 'document_total_time_limit')
            detail = save(job / 'document.json', _shape(doc, 'document'))
            record['documents'].append({k: doc[k] for k in ('id', 'sources', 'outputs', 'page_count', 'page_previews')} | {'detail': detail})
            _budget(attempt, manifest_path, record['accounting']['limit'], reserve=750000, extra=record['accounting']['external_metadata'], reused=record['accounting']['reused_jobs'])
        candidate = save(attempt / 'record.json', _shape(record, 'record'))
        _inspect(reference(candidate), reviewed=False, science=False)
        return {'status': 'awaiting_all_page_review', 'record': candidate, 'page_counts': {d['id']: d['page_count'] for d in record['documents']}}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        failure = save(attempt / 'failure.json', {'schema_version': 1, 'kind': 'native_delivery_failure', 'state': 'failed', 'owner': binding,
                       'manifest': record['manifest'], 'context': ref(attempt / 'context.json'), 'runs': runs,
                       'documents': record['documents'], 'code': str(exc)[:2000]})
        pointer = delivery / 'current.json'
        if pointer.exists():
            current = load_json(local_path(pointer, regular=True)); current.update(state='historical', latest_failure=failure); atomic(pointer, current)
        return {'status': 'failed', 'code': str(exc), 'failure': failure}


def promote(manifest_path, binding, candidate_record, layout_review_path, *, edition_evidence=None):
    if _manifest_version(manifest_path, binding, allow_v3_read=True) == 3:
        require(edition_evidence is not None, 'edition_promotion_evidence_required')
        return _edition_delegate('edition_review', 'promote')(
            manifest_path, binding, candidate_record, layout_review_path, edition_evidence=edition_evidence)
    require(edition_evidence is None, 'historical_delivery_edition_evidence')
    m, scope = load_manifest(manifest_path, binding)
    candidate_record = local_path(candidate_record, regular=True)
    candidate_ref = ref(candidate_record)
    record, inspected, retained = _inspect(candidate_record, checkpoint='candidate_submission', reviewed=False, science=False)
    require(record['owner'] == binding and retained == scope and record['state'] == 'pending_review' and record['manifest'] == ref(manifest_path), 'promotion_owner_or_candidate')
    reviewpath = local_path(layout_review_path, regular=True); require(reviewpath.is_relative_to(scope), 'review_scope')
    reference(candidate_ref)
    review_ref = ref(reviewpath)
    validate_review(record, load_json(reference(review_ref)), candidate_ref)
    # Query evidence exists now; accepted-result science/correspondence is separate.
    require(m == inspected, 'promotion_manifest_changed')
    _inspect_acceptance(candidate_ref, record, m)
    admitted_scope(binding)
    reference(candidate_ref)
    reference(review_ref)
    record.update(state='accepted', candidate=candidate_ref, layout_review=review_ref)
    delivery = local_path(ROOT / m['delivery_root']); edition = delivery / 'editions' / uuid.uuid4().hex
    edition.mkdir(parents=True)
    accepted = save(edition / 'accepted.json', record)
    _inspect(reference(accepted), checkpoint='final_delivery')
    pointer = atomic(delivery / 'current.json', {'state': 'current', 'record': accepted, 'manifest': ref(manifest_path),
                                              'publication': None, 'latest_failure': None})
    return {'status': 'accepted', 'record': accepted, 'current_pointer': pointer}


def _family_candidate(request, record, m, scope):
    old = load_json(reference(request['family_snapshot']))
    value = records.shape(load_json(reference(request['family_candidate'])), 'family')
    records.exact_refs(value)
    require(request['family_path'] == 'Research/manuscript-family.json' and
            request['family_sha256'] == request['family_snapshot']['sha256'], 'publication_family_expected')
    require(reference(request['family_snapshot']).is_relative_to(scope) and reference(request['family_candidate']).is_relative_to(scope), 'publication_family_source_scope')
    review = _shape(load_json(reference(request['family_review'])), 'family_review')
    require(review['candidate'] == request['family_candidate'] and review['old_snapshot'] == request['family_snapshot'] and
            review['reviewer'].strip() and review['evidence'], 'publication_family_review')
    for r in review['evidence']: reference(r)
    require(value['schema'] == {'path': records.SCHEMAS['research'][0], 'sha256': records.SCHEMAS['research'][1]} and
            value['root'] == 'aether-flow-ontology', 'publication_family_schema')
    original = {d['document_id']: d for d in old['documents']}; successor = {d['document_id']: d for d in value['documents']}
    built = {d['id']: d for d in record['documents']}; declarations = {d['id']: d for d in m['documents']}
    destinations = {d['document_id']: d for d in request['destinations']}
    require(len(successor) == len(value['documents']) == len(original) == len(old['documents']) == 9 and
            set(original) == set(successor) == set(built) == set(declarations) == set(destinations) == set(records.FAMILY_OUTPUTS), 'publication_family_coverage')
    require(len(request['destinations']) == 9, 'publication_destination_duplicate')
    require(len({d['entrypoint']['path'].casefold() for d in value['documents']}) == 9, 'family_path_collision')
    for identity, d in successor.items():
        before = original[identity]; declared = declarations[identity]; summary = built[identity]; dest = destinations[identity]
        require(d['pdf_path'] == before['pdf_path'] == dest['path'] == declared['canonical_pdf'] == records.FAMILY_OUTPUTS[identity], 'publication_destination_changed')
        require(d['role'] == before['role'] and d['original_source'] == before.get('original_source', before['entrypoint']) and
                d['original_pdf'] == before['original_pdf'] == dest['original_pdf'], 'publication_original_changed')
        require(d['original_pdf']['path'] == 'Verification/aether-initialization/research-records/original-pdfs/' + identity + '.pdf', 'publication_original_path')
        require(d['original_source']['path'].endswith('.tex'), 'publication_original_format')
        require(d['accepted_predecessor'] is not None and d['accepted_predecessor']['sha256'] == dest['expected_sha256'] and
                d['accepted_predecessor'] != d['original_pdf'] and reference(d['accepted_predecessor']).is_relative_to(scope), 'publication_predecessor_required')
        require(d['current_delivery'] == {'manifest': request['manifest'], 'record': request['record'], 'document_id': identity,
                                         'pdf': summary['outputs'][0]} and dest['candidate_sha256'] == summary['outputs'][0]['sha256'], 'publication_current_binding')
        require(d['entrypoint'] == records.composition(declared['composition'])['entrypoint'] and d['composition'] == declared['composition'] and
                declared['channel'] == 'accepted_result' and d['build_status'] == 'current_compatible_build' and
                d['visual_status'] == 'every_page_reviewed_current', 'publication_family_lifecycle')
        records.span(d['role_source']); records.composition(d['composition'])
        require(all(any(r == s for s in summary['sources']) for r in
                    [d['entrypoint'], *d['fragments'], *d['dependencies']]), 'family_delivery_source_coverage')
        require(d['entrypoint']['path'].startswith('aether-flow-ontology/') and d['entrypoint']['path'].endswith('.typ'), 'publication_family_source')
    records.span(value['overlap']['source'])
    return value


def _publication_step_state(step, actual_hash, actual_mode, expected_hash, candidate_hash):
    """Pure exact-request recovery gate; no rollback or unrelated overwrite."""
    if step is None:
        require(actual_hash == expected_hash, 'publication_target_changed')
        return 'unprepared'
    require(step['expected_sha256'] == expected_hash and step['candidate_sha256'] == candidate_hash and
            step['previous_mode'] == actual_mode, 'publication_step_changed')
    require(step['state'] in ('prepared', 'published'), 'publication_step_state')
    if step['state'] == 'published':
        require(actual_hash == candidate_hash, 'published_target_changed'); return 'published'
    require(actual_hash in (expected_hash, candidate_hash), 'publication_target_changed')
    return 'published' if actual_hash == candidate_hash else 'prepared'


def _fsync_parent(path):
    descriptor = os.open(Path(path).parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try: os.fsync(descriptor)
    finally: os.close(descriptor)


def _publication_pointer(path, request):
    value = load_json(local_path(path, regular=True))
    closed(value, 'state record manifest publication latest_failure', 'delivery_pointer_shape')
    require(value['record'] == request['record'] and value['manifest'] == request['manifest'] and
            value['state'] == 'current', 'publication_pointer_changed')
    return value


def _recover_checkpoints(transaction, initial):
    """Reopen durable orphan leaves before advancing their mutable journal link."""
    leaves = sorted(transaction.glob('journal-[0-9][0-9][0-9][0-9].json'))
    require(len(leaves) <= 200, 'publication_checkpoint_bound')
    current = load_json(local_path(transaction / 'journal.json', regular=True)) if (transaction / 'journal.json').exists() else None
    latest = initial; seen_current = current is None
    for number, path in enumerate(leaves, 1):
        require(path.name == f'journal-{number:04}.json', 'publication_checkpoint_gap')
        value = load_json(local_path(path, regular=True))
        closed(value, 'schema_version state request owner record steps family family_pending family_mode sequence failure', 'publication_journal_shape')
        require(value['sequence'] == number and value['request'] == initial['request'] and
                value['owner'] == initial['owner'] and value['record'] == initial['record'], 'publication_checkpoint_identity')
        if current == value: seen_current = True
        latest = value
    require(seen_current, 'publication_mutable_journal_unbound')
    return latest


def _checkpoint(transaction, journal):
    journal['sequence'] += 1
    path = transaction / f'journal-{journal["sequence"]:04}.json'
    if path.exists():
        require(local_path(path, regular=True).read_bytes() == encoded(journal), 'publication_checkpoint_collision')
        immutable = ref(path)
    else: immutable = save(path, journal)
    atomic(transaction / 'journal.json', journal)
    return immutable


def publish(manifest_path, binding, request_path):
    if _manifest_version(manifest_path, binding, allow_v3_read=True) == 3:
        return _edition_delegate('edition_publication', 'publish')(manifest_path, binding, request_path)
    m, scope = load_manifest(manifest_path, binding)
    request_path = local_path(request_path, regular=True); require(request_path.is_relative_to(scope), 'publication_request_scope')
    request = _shape(load_json(request_path), 'publication_request')
    require(request['manifest'] == ref(manifest_path), 'publication_manifest')
    record, _, retained = _inspect(reference(request['record']), checkpoint='final_delivery')
    require(retained == scope and record['owner'] == binding, 'publication_owner')
    family = _family_candidate(request, record, m, scope)
    task = task_record(binding)
    grants = task['orchestration']['assignments'][binding['assignment']]['fit']['writes']
    records.exact_refs(request, task['orchestration']['assignments'][binding['assignment']]['fit']['reads'])
    require(request['family_path'] in grants and all(d['path'] in grants for d in request['destinations']), 'publication_exact_file_grants')
    delivery = local_path(ROOT / m['delivery_root']); family_path = local_path(ROOT / request['family_path'], regular=True)
    transaction = local_path(delivery / 'publications' / sha(request_path)); transaction.mkdir(parents=True, exist_ok=True)
    journal_path = transaction / 'journal.json'
    initial = {
        'schema_version': 1, 'state': 'prepared', 'request': ref(request_path), 'owner': binding, 'record': request['record'],
        'steps': [], 'family': None, 'family_pending': None, 'family_mode': stat.S_IMODE(family_path.stat().st_mode), 'sequence': 0, 'failure': None}
    journal = _recover_checkpoints(transaction, initial)
    closed(journal, 'schema_version state request owner record steps family family_pending family_mode sequence failure', 'publication_journal_shape')
    require(journal['request'] == ref(request_path) and journal['owner'] == binding and journal['record'] == request['record'], 'publication_resume_identity')
    require(len({s['path'] for s in journal['steps']}) == len(journal['steps']), 'publication_duplicate_step')
    require(type(journal['schema_version']) is int and journal['schema_version'] == 1 and
            journal['state'] in ('prepared', 'partial_or_blocked', 'published'), 'publication_journal_state')
    if journal['family']:
        require(journal['family'] == {'path': request['family_path'], 'sha256': request['family_candidate']['sha256']}, 'publication_journal_family')
    if journal['family_pending']:
        require(Path(journal['family_pending']['path']).parent == transaction.relative_to(ROOT) and
                journal['family_pending']['sha256'] == request['family_candidate']['sha256'], 'publication_journal_family_pending')
    pointer_path = delivery / 'current.json'
    _publication_pointer(pointer_path, request)

    def publication_budget(reserve=500000):
        extra = [*record['accounting']['external_metadata'], request['record'], record['candidate'], record['layout_review'],
                 ref(request_path), request['family_snapshot'], request['family_candidate'], request['family_review']]
        extra += [d['accepted_predecessor'] for d in family['documents']]
        _budget(local_path(ROOT / record['staging_root']), manifest_path, m['limits']['staging_output_bytes'],
                extra=extra, reused=record['accounting']['reused_jobs'], folders=(transaction,), reserve=reserve)

    def checkpoint():
        publication_budget()
        return _checkpoint(transaction, journal)

    try:
        steps = {s['path']: s for s in journal['steps']}
        require(set(steps) <= {d['path'] for d in request['destinations']}, 'publication_unknown_step')
        for step in steps.values():
            closed(step, 'path state expected_sha256 candidate_sha256 previous_mode backup', 'publication_step_shape')
            doc = next(d for d in family['documents'] if d['pdf_path'] == step['path'])
            require(step['backup'] == doc['accepted_predecessor'], 'publication_backup_changed')
        family_hash = sha(family_path)
        require(stat.S_IMODE(family_path.stat().st_mode) == journal['family_mode'], 'publication_family_mode_changed')
        if journal['family_pending'] and family_hash == request['family_candidate']['sha256']:
            journal['family'] = ref(family_path); journal['family_pending'] = None; checkpoint()
        require(family_hash == (journal['family']['sha256'] if journal['family'] else request['family_sha256']), 'publication_family_changed')
        for dest in request['destinations']:
            step = steps.get(dest['path']); target = local_path(ROOT / dest['path'], regular=True)
            state = _publication_step_state(step, sha(target), stat.S_IMODE(target.stat().st_mode), dest['expected_sha256'], dest['candidate_sha256'])
            if step:
                reference(step['backup'])
                if state == 'published' and step['state'] == 'prepared': step['state'] = state; checkpoint()
        for dest in request['destinations']:
            step = steps.get(dest['path'])
            if step and step['state'] == 'published': continue
            admitted_scope(binding); _inspect(reference(request['record']), checkpoint='final_delivery')
            _publication_pointer(pointer_path, request)
            target = local_path(ROOT / dest['path'], regular=True)
            doc = next(d for d in family['documents'] if d['document_id'] == dest['document_id'])
            if step is None:
                predecessor = doc['accepted_predecessor']; reference(predecessor)
                require(sha(target) == dest['expected_sha256'], 'publication_target_changed')
                step = {'path': dest['path'], 'state': 'prepared', 'expected_sha256': dest['expected_sha256'],
                        'candidate_sha256': dest['candidate_sha256'], 'previous_mode': stat.S_IMODE(target.stat().st_mode), 'backup': predecessor}
                journal['steps'].append(step); steps[dest['path']] = step; checkpoint()
            staged = transaction / (dest['document_id'] + '-' + uuid.uuid4().hex + '.pdf')
            publication_budget(reference(doc['current_delivery']['pdf']).stat().st_size + 500000)
            _copy(reference(doc['current_delivery']['pdf']), staged, dest['candidate_sha256'], m['limits']['staging_output_bytes'], time.monotonic() + 30)
            require(sha(target) == dest['expected_sha256'] and stat.S_IMODE(target.stat().st_mode) == step['previous_mode'], 'publication_target_changed_before_replace')
            os.chmod(staged, step['previous_mode']); os.replace(staged, target)
            _fsync_parent(target)
            require(sha(target) == dest['candidate_sha256'], 'publication_posthash')
            step['state'] = 'published'; checkpoint()
        require(all(s['state'] == 'published' for s in journal['steps']) and len(journal['steps']) == 9, 'publication_complete_coverage')
        _family_candidate(request, record, m, scope)
        for d in request['destinations']: require(sha(local_path(ROOT / d['path'], regular=True)) == d['candidate_sha256'], 'publication_final_pdf_changed')
        if journal['family'] is None:
            admitted_scope(binding); require(sha(family_path) == request['family_sha256'], 'publication_family_changed_before_replace')
            _publication_pointer(pointer_path, request)
            candidate = reference(request['family_candidate'])
            staged = transaction / ('family-' + uuid.uuid4().hex + '.json')
            _copy(candidate, staged, request['family_candidate']['sha256'], 250000, time.monotonic() + 30)
            journal['family_pending'] = ref(staged); checkpoint()
            os.chmod(staged, journal['family_mode']); os.replace(staged, family_path)
            _fsync_parent(family_path)
            journal['family'] = ref(family_path); journal['family_pending'] = None; checkpoint()
        journal['state'] = 'published'; journal['failure'] = None; published = checkpoint()
        pointer = _publication_pointer(pointer_path, request)
        pointer.update(state='current', publication=published, latest_failure=None); atomic(pointer_path, pointer)
        # The strict reader sees actual canonical PDFs and a completed publication.
        # The reviewed candidate was validated separately before any replacement.
        records.validate_family(request['family_path'])
        return {'status': 'published', 'record': request['record'], 'journal': published, 'family': journal['family']}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        journal['state'] = 'partial_or_blocked'; journal['failure'] = str(exc)[:2000]; failed = checkpoint()
        if pointer_path.exists():
            pointer = load_json(local_path(pointer_path, regular=True))
            if pointer.get('record') == request['record']:
                pointer['publication'] = failed; atomic(pointer_path, pointer)
        return {'status': 'partial_or_blocked', 'code': str(exc), 'journal': failed,
                'recovery': 'Resume only this immutable request with current same-owner admission and exact pre/post hashes/modes. No automatic rollback.'}
