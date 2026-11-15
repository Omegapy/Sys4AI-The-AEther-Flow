"""Pure, bounded native record validation; acceptance stays with its exact owners.

Runtime-specific evidence is read by the fixed formal/delivery adapters. This
module never runs a compiler, probes an external service or imports a TeX runner.
"""
from __future__ import annotations

import hashlib
import importlib
import json
from contextvars import ContextVar
from functools import wraps
from pathlib import Path
from source_records import (task_record, ROOT, RecordError, require, reference, load_json, sha,
                            safe_relative, local_path, admitted_scope, retained_scope, _task)

SCHEMAS = {'research': ('tools/physics/schema/research-manifest-v2.json', '816e19763edead44a77c7aa1762d9a52883e812cef9d9a0013376f57ef552e03'), 'artifact': ('tools/physics/schema/artifact-manifest-v2.json', '5c9847145fd3edd2e358675324b2b02c82f84af5722c820e11168cd91c7b6c85')}


def identity(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'),
                                     ensure_ascii=False, allow_nan=False).encode()).hexdigest()


def schema(kind='research'):
    from validate_research import schema_preflight
    path, digest = SCHEMAS[kind]
    value = load_json(reference({'path':path,'sha256':digest}))
    schema_preflight(value)
    return value['$defs']


def shape(value, kind, *, artifact=False):
    from validate_research import check_shape
    definitions = schema('artifact' if artifact else 'research')
    check_shape(value, definitions[kind], definitions)
    return value


def leaf(ref, kind, reads=None):
    return shape(load_json(reference(ref, reads)), kind)


def refs(value):
    if isinstance(value, dict):
        if set(value) == {'path','sha256'}:
            yield value
        else:
            for child in value.values():
                yield from refs(child)
    elif isinstance(value, list):
        for child in value:
            yield from refs(child)


def exact_refs(value, reads=None):
    seen = {}
    items = list(refs(value))
    require(len(items) <= 200, 'record_reference_count')
    for ref in items:
        alias = ref['path'].casefold()
        require(alias not in seen or seen[alias] == ref, 'reference_alias_or_version')
        seen[alias] = ref
        reference(ref, reads)


def owner(value, *, current=False, writer_paths=()):
    shape(value, 'owner')
    scope = retained_scope(value['binding'], value['admission'])
    admitted = task_record(value['binding'], value['admission'])
    assignment = admitted['orchestration']['assignments'][value['binding']['assignment']]
    require(assignment['baseline'] == value['baseline'] and assignment['role_reads'],
            'record_owner_baseline_or_reads')
    for raw in writer_paths:
        require(any(raw == p or raw.startswith(p.rstrip('/')+'/') for p in assignment['fit']['writes']),
                'record_writer_scope')
    if current:
        require(admitted_scope(value['binding']) == scope, 'record_owner_scope_changed')
    return assignment



def manager_owner(value, *, record=None):
    """Retained sole-writer authority uses the manager's own exact grant.

    It does not add a physics worker namespace or issue a current write lease.
    """
    shape(value,'owner')
    binding = value['binding']
    current, provider, folder = _task(binding)
    saved = task_record(binding, value['admission'])
    path = local_path(ROOT / safe_relative(value['admission']['path']), regular=True)
    require(saved['task_id']==current['task_id'], 'owner_admission_task')
    o = saved['orchestration']; a = o['assignments'].get(binding['assignment'])
    require(a is not None and a['function']=='manager' and o['manager_id']==binding['assignment']
            and o['writer']==binding['actor'] and a['native_id']==binding['actor']
            and o['execution_id']==binding['execution'] and o['generation']==binding['generation']
            and a['generation']==binding['generation'] and o['stage']=='active'
            and a['state']=='active' and a['native_receipt'] and a['role_reads']
            and a['baseline']==value['baseline'], 'manager_approval_authority')
    require(sum(path.parent == ROOT / safe_relative(w) for w in a['fit']['writes'])==1,
            'manager_admission_exact_grant')
    if record is not None:
        require(reference(record).is_relative_to(path.parent), 'manager_record_scope')
    require(a['role_reads']['agents_sha256']==a['role']['agents_sha256'] and
            a['role_reads']['role_sha256']==a['role']['role_sha256'], 'manager_role_reads')
    return a

def span(value, reads=None):
    shape(value, 'source_span')
    path = reference(value['source'], reads)
    data = path.read_bytes()
    data.decode('utf-8')
    lines = data.splitlines(keepends=True)
    start, end = value['start_line'], value['end_line']
    require(1 <= start <= end <= len(lines), 'source_span_lines')
    require(hashlib.sha256(b''.join(lines[start-1:end])).hexdigest() == value['span_sha256'],
            'source_span_changed')
    return path


def composition(ref, reads=None):
    value = leaf(ref, 'composition', reads)
    exact_refs(value, reads)
    require(value['entrypoint']['path'].endswith('.typ'), 'composition_entrypoint')
    sources = [value['entrypoint']] + value['includes']
    require(len({r['path'].casefold() for r in sources}) == len(sources), 'composition_source_alias')
    require(all(r['path'].endswith('.typ') for r in sources), 'composition_native_source')
    return value


_target_stack = ContextVar('physics_target_stack', default=())


def acyclic_target(function):
    @wraps(function)
    def checked(ref, reads=None):
        key = identity(ref); stack = _target_stack.get()
        require(key not in stack, 'circular_target_support')
        require(len(stack) < 32, 'target_depth_bound')
        token = _target_stack.set(stack + (key,))
        try:
            return function(ref, reads)
        finally:
            _target_stack.reset(token)
    return checked


@acyclic_target
def target(ref, reads=None):
    value = leaf(ref, 'frozen_target', reads)
    exact_refs(value, reads)
    q = load_json(reference(value['question'], reads))
    question(q, reads)
    declarations = [(d['module'],d['declaration']) for d in value['declarations']]
    require(len(set(declarations)) == len(declarations), 'target_declaration_collision')
    policy = leaf(value['trust_policy'], 'axiom_policy', reads)
    exact_refs(policy, reads)
    require(policy['toolchain'] == value['toolchain'], 'target_policy_toolchain')
    require(set(policy['permitted']) <= {'propext','Classical.choice','Quot.sound'} and
            len(set(policy['permitted'])) == len(policy['permitted']) and
            'sorryAx' in policy['forbidden'] and
            not set(policy['permitted']) & set(policy['forbidden']), 'axiom_policy')
    return value


def locator(value, reads=None, *, document=None, proof=False):
    shape(value, 'locator')
    kind = value['kind']
    if kind == 'source_span':
        span(value['span'], reads)
        require(not proof, 'provenance_is_not_proof')
        return {'applicability':'unverified','kind':kind}
    if kind == 'typst_label':
        path = span(value['span'], reads)
        c = composition(value['composition'], reads)
        require(value['document_id'] == c['document_id'] and
                value['span']['source'] in [c['entrypoint']] + c['includes'] and
                path.suffix == '.typ', 'locator_document_source_mismatch')
        if document:
            require(value['document_id'] == document['document_id'] and
                    value['composition'] == document['composition'], 'locator_document_identity')
        require(not proof, 'narrative_is_not_proof')
        # Authored labels are inert identifiers until qualified query evidence.
        return {'applicability':'unverified','kind':kind}
    require(reference(value['source'], reads).suffix == '.lean', 'lean_source_format')
    t = target(value['target'], reads)
    expected = next((d for d in t['declarations'] if (d['module'],d['declaration']) ==
                     (value['module'],value['declaration'])), None)
    if value['declaration_kind'] in ('theorem','definition'):
        require(expected is not None and expected['declaration_kind'] == value['declaration_kind'],
                'lean_target_identity')
    else:
        require(expected is None, 'lean_target_kind_mismatch')
    require(not proof or value['declaration_kind'] == 'theorem', 'theorem_required')
    if value['export'] is None:
        require(not proof, 'lean_export_required')
        return {'applicability':'unverified','kind':kind}
    exported = leaf(value['export'], 'declaration_export', reads)
    exact_refs(exported, reads)
    require(all(exported[k] == value[k] for k in ('source','module','declaration','declaration_kind','target')),
            'lean_export_identity')
    require(expected is None or all(exported[k] == expected[k] for k in ('elaborated_type','serializer')),
            'lean_target_changed')
    require(all(exported[k] == t[k] for k in ('environment_closure','exporter')), 'lean_environment_changed')
    return {'applicability':'unverified','kind':kind, 'export':value['export']}


def acyclic(graph, code):
    active, done = set(), set()
    def visit(key):
        require(key not in active, code)
        if key in done:
            return
        active.add(key)
        for dep in graph[key]:
            require(dep in graph, 'missing_dependency')
            visit(dep)
        active.remove(key); done.add(key)
    for key in graph:
        visit(key)


def question(value, reads=None, documents=None):
    shape(value, 'question'); exact_refs(value, reads)
    span(value['original'], reads)
    require(value['mode'] != 'fixed_assumption_audit' or not value['additions'], 'fixed_audit_added_premise')
    assumptions = value['source_assumptions'] + value['source_to_target']['structural_premises']
    rows = [(a['assumption_id'],a['dependencies']) for a in assumptions]
    rows += [(a['addition_id'],a['dependencies']) for a in value['additions']]
    require(len(dict(rows)) == len(rows), 'premise_id_collision')
    acyclic(dict(rows), 'circular_premise_support')
    locators = [value['interpreted'],value['admissible_models']['statement'],
                value['target']['subtarget'],value['target']['regime']]
    locators += value['permitted_reconstructions'] + [r['statement'] for r in assumptions]
    for row in value['additions']:
        locators += [row['statement'],row['purpose']]
    approximation = value['target']['approximation']
    require(value['target']['precision'] not in ('approximate','asymptotic') or approximation is not None,
            'approximation_scope_missing')
    if approximation is not None:
        locators.append(approximation)
    for loc in locators:
        locator(loc, reads)
        if documents and loc['kind'] == 'typst_label':
            require(any(loc['document_id'] == d['document_id'] and loc['composition'] == d['composition']
                        for d in documents), 'question_document_source_mismatch')
    require(value['admissible_models']['state'] == 'unresolved' or value['admissible_models']['evidence'],
            'model_existence_evidence_missing')
    return value


def formal(ref, reads=None, *, statement=None):
    return _formal(ref, reads, statement=statement)


def _formal(ref, reads=None, *, statement=None, checks=None):
    value = leaf(ref, 'formal_check', reads)
    exact_refs(value, reads)
    t = target(value['target'], reads)
    require(all(value[k] == t[k] for k in ('toolchain','exporter','rechecker','trust_policy')),
            'formal_target_context')
    approval = leaf(value['target_approval'], 'target_approval', reads)
    exact_refs(approval, reads)
    approver = manager_owner(approval['owner'], record=value['target_approval'])
    require(approval['target'] == value['target'] and approval['decision'] == 'approved', 'target_not_approved')
    require(approver['function'] == 'manager', 'target_approval_owner')
    checker = owner(value['admission'])
    require(approval['owner']['binding'] != value['admission']['binding'], 'candidate_self_approval')
    trusted = [value['target_approval'],value['target'],t['exporter'],t['rechecker'],t['trust_policy'],
               t['toolchain'],t['environment_closure'],t['source_model']]
    trusted += [d['target_specification_source'] for d in t['declarations']]
    require(not any(any(r['path'] == w or r['path'].startswith(w.rstrip('/')+'/')
                        for w in checker['fit']['writes']) for r in trusted), 'candidate_trusted_write_overlap')
    for key in ('target_match','axiom_audit','kernel_recheck'):
        obs = value[key]
        require(obs['state'] == 'passed' and obs['applicability'] == 'current' and obs['evidence'],
                'formal_gate_incomplete:' + key)
    require(value['scientific_review'] and value['nonvacuity_review'], 'formal_scientific_review_missing')
    exports = [leaf(r,'declaration_export',reads) for r in value['exports']]
    require(len({(e['module'],e['declaration']) for e in exports}) == len(exports), 'formal_export_collision')
    require({(e['module'],e['declaration']) for e in exports} ==
            {(d['module'],d['declaration']) for d in t['declarations']}, 'formal_export_coverage')
    if statement:
        require(statement['target'] == value['target'] and statement['export'] in value['exports'],
                'formal_statement_binding')
        locator(statement, reads, proof=True)
    if checks is not None:
        checks.require(ref, reads)
        return None
    return _observed_formal(ref, reads)


class _FormalReadRequirements:
    """Collect exact structural proof work for one complete delivery inspection."""

    def __init__(self):
        self._required = {}

    def require(self, ref, reads):
        scope = None if reads is None else tuple(reads)
        self._required.setdefault((ref['path'], ref['sha256'], scope), dict(ref))

    def validate(self):
        # No earlier successful proof is assumed current. This runs the
        # complete owner once per exact package and grant in this operation.
        for (_, _, scope), ref in self._required.items():
            _observed_formal(ref, scope)


def _observed_formal(ref, reads):
    try:
        adapter = importlib.import_module('formal_check')
    except ModuleNotFoundError as exc:
        if exc.name != 'formal_check':
            raise
        raise RecordError('formal_validator_unavailable') from exc
    require(callable(getattr(adapter, 'validate_record', None)), 'formal_validator_unavailable')
    observed = adapter.validate_record(ref, reads=reads)
    require(isinstance(observed, dict) and observed.get('status') == 'current' and
            observed.get('record') == ref, 'formal_evidence_not_current')
    return observed



def formal_statement(statement, reads=None):
    """Observed elaboration is independent of proof acceptance and nonvacuity."""
    require(statement['kind']=='lean_declaration' and statement['export'] is not None, 'statement_export_required')
    locator(statement,reads)
    try:
        adapter = importlib.import_module('formal_check')
    except ModuleNotFoundError as exc:
        if exc.name != 'formal_check':
            raise
        raise RecordError('formal_validator_unavailable') from exc
    require(callable(getattr(adapter,'validate_statement',None)), 'formal_validator_unavailable')
    observed = adapter.validate_statement(statement,reads=reads)
    require(isinstance(observed,dict) and observed.get('status')=='current' and
            observed.get('statement')==statement, 'formal_statement_not_current')
    return observed

def current_delivery(delivery, sources, reads=None):
    return _current_delivery(delivery, sources, reads)


def _current_delivery(delivery, sources, reads=None, *, checked=None):
    from source_records import freshness
    shape(delivery,'delivery'); exact_refs(delivery,reads)
    record = load_json(reference(delivery['record'], reads))
    manifest = reference(delivery['manifest'], reads)
    if checked is None:
        observed = freshness(manifest, record['owner'], checkpoint='final_delivery')
    else:
        key = (identity(delivery['manifest']), identity(delivery['record']))
        if key not in checked:
            root = safe_relative(load_json(manifest)['delivery_root'])
            path = local_path(ROOT / root / 'current.json', regular=True)
            pointer = {'path':str(path.relative_to(ROOT)), 'sha256':sha(path)}
            observed = freshness(manifest, record['owner'], checkpoint='final_delivery')
            for ref in (delivery['record'], delivery['manifest'], pointer):
                reference(ref)
            checked[key] = (observed, pointer, delivery['manifest'], delivery['record'])
        else:
            observed, pointer, _, _ = checked[key]
            reference(pointer)
    require(observed['status'] == 'current' and
            {k:observed['record'][k] for k in ('path','sha256')} == delivery['record'], 'document_delivery_not_current')
    doc = next((d for d in record['documents'] if d['id'] == delivery['document_id']), None)
    require(doc is not None and all(any(s['path']==r['path'] and s['sha256']==r['sha256']
                    for s in doc['sources']) for r in sources), 'document_source_delivery_mismatch')
    require(delivery['pdf'] in [{k:p[k] for k in ('path','sha256')} for p in doc['outputs']], 'document_pdf_binding')
    return observed


def correspondence(ref, document, results, reads=None, *, accepted=False):
    return _correspondence(ref, document, results, reads, accepted=accepted)


def _correspondence(ref, document, results, reads=None, *, accepted=False, checks=None):
    value = leaf(ref,'correspondence',reads); exact_refs(value,reads); owner(value['reviewer'])
    require(value['document_id'] == document['document_id'] and value['composition'] == document['composition'],
            'correspondence_document')
    claims, labels, result_ids = set(),set(),set()
    mapping = {'formalized_checked':'formal','formalized_conditional':'conditional_formal',
               'legacy_argument_unformalized':'nonformal_argument', 'requires_specification':'open_specification'}
    for row in value['claims']:
        loc = row['narrative']; locator(loc,reads,document=document)
        require(row['claim_id'] not in claims and loc['label'] not in labels, 'correspondence_duplicate_claim')
        claims.add(row['claim_id']); labels.add(loc['label'])
        if row['result_id'] is not None:
            require(row['result_id'] in results, 'correspondence_unknown_result')
            result = results[row['result_id']]
            require(result['document_id'] == document['document_id'] and result['narrative'] == loc,
                    'correspondence_result_identity')
            expected = mapping.get(result['disposition'])
            require(expected is None or row['evidence_kind'] == expected, 'correspondence_disposition')
            if result['disposition'] == 'interpretive_or_methodological':
                require(row['evidence_kind'] in ('interpretation','methodology'), 'correspondence_disposition')
            result_ids.add(row['result_id'])
        if row['evidence_kind'] in ('formal','conditional_formal'):
            require(row['result_id'] is not None, 'correspondence_formal_result_required')
            for r in row['evidence']:
                if checks is None:
                    formal(r, reads, statement=results[row['result_id']]['statement'])
                else:
                    _formal(r, reads, statement=results[row['result_id']]['statement'], checks=checks)
    if accepted:
        require(value['review_state'] == 'reviewed' and not value['findings'], 'correspondence_review_pending')
        require(set(value['checked_dimensions']) == {'quantifiers','premises','domain','precision','locality',
                'dimensions','solution_class','repeated_claims'}, 'correspondence_scope_incomplete')
        from validate_delivery import validate_labels
        validate_labels(document['composition'], [r['narrative'] for r in value['claims']], document['delivery'])
    return result_ids


def result(value, q, doc, reads=None):
    return _result(value, q, doc, reads)


def _result(value, q, doc, reads=None, *, checks=None):
    shape(value,'result'); exact_refs(value,reads)
    statement = value['statement']; locator(statement,reads)
    locator(value['narrative'],reads,document=doc)
    for loc in value['assumptions'] + [s['locator'] for s in value['support']]:
        locator(loc,reads)
    outcome = value['outcome']
    for loc in [outcome['extent']] + outcome['conditions'] + outcome['limitations'] + outcome['continuation']:
        locator(loc,reads)
    kinds = {s['kind'] for s in value['support']}
    require(outcome['nonvacuity']['state'] == 'unresolved' or outcome['nonvacuity']['evidence'], 'nonvacuity_evidence_missing')
    status = value['statuses']; argument = status['argument']; disposition = value['disposition']
    require(argument != 'complete_candidate' or 'proof' in kinds, 'complete_without_argument')
    require(argument != 'incomplete' or 'gap' in kinds, 'incomplete_without_gap')
    require(argument != 'refuted' or 'counterexample' in kinds, 'refuted_without_witness')
    if outcome['kind'] == 'verified_derivation':
        require(argument == 'complete_candidate' and 'proof' in kinds, 'derivation_without_argument')
        require(outcome['nonvacuity']['state'] == q['admissible_models']['state'] == 'supported', 'vacuous_derivation')
    elif outcome['kind'] == 'counterexample_to_entailment':
        require('counterexample' in kinds and outcome['nonvacuity']['state'] == 'supported', 'counterexample_without_admissible_witness')
    elif outcome['kind'] == 'scoped_obstruction':
        require('proof' in kinds and outcome['conditions'] and outcome['limitations'], 'obstruction_without_scope_or_argument')
    else:
        require(outcome['limitations'], 'unresolved_search_without_limits')
    if outcome['source_to_target_claim']:
        require(not q['source_to_target']['imports_target_as_premise'] and q['source_to_target']['circularity_evidence']
                and all(a['origin'] != 'imported_benchmark' for a in q['source_assumptions'] +
                        q['source_to_target']['structural_premises']), 'target_import_is_not_recovery')
    for dimension,positive in [('scientific_review','checked_within_stated_scope'),('computation','observed'),
                               ('editorial','reviewed'),('visual','every_page_reviewed'),
                               ('correspondence','reviewed'),('distribution','authorized_release')]:
        require(status[dimension]['state'] != positive or status[dimension]['evidence'], 'unsupported_status_promotion')
    require(status['scientific_review']['independence'] != 'supported' or status['scientific_review']['evidence'],
            'independence_evidence_missing')
    require(value['lifecycle']['state'] == 'current' or value['lifecycle']['evidence'], 'unsupported_lifecycle')
    require(disposition not in ('legacy_argument_unformalized','formal_statement_only','requires_specification')
            or value['obligations'], 'specific_obligations_required')
    require(disposition != 'superseded_with_reason' or
            value['lifecycle']['state'] == 'superseded' and value['obligations'], 'superseded_reason_missing')
    f = status['formal']
    if statement['kind']=='lean_declaration':
        frozen = target(statement['target'],reads)
        require(load_json(reference(frozen['question'],reads))==q, 'formal_question_mismatch')
        permitted = [a['statement'] for a in q['source_assumptions'] + q['source_to_target']['structural_premises']]
        permitted += [a['statement'] for a in q['additions'] if a['status']!='proposed']
        require(all(a in permitted for a in value['assumptions']), 'formal_assumption_context')
    proof = f['proof']['state'] == 'passed'
    require(disposition not in ('formalized_checked','formalized_conditional') or proof, 'formal_disposition_without_proof')
    require(not proof or disposition in ('formalized_checked','formalized_conditional'), 'proof_disposition_mismatch')
    if f['statement']['state'] == 'passed':
        require(statement['kind']=='lean_declaration' and f['statement']['evidence'] and
                f['statement']['applicability']=='current', 'formal_statement_evidence_required')
        # A joined delivery still checks this exact statement against its
        # immutable full proof and validates every selected export below.
        # Keep the ordinary standalone statement observation otherwise.
        if not proof or checks is None:
            formal_statement(statement,reads)
    if proof:
        require(statement['kind']=='lean_declaration' and f['admission'] is not None and f['evidence'],
                'formal_evidence_required')
        require(f['proof']['applicability'] == 'current' and f['statement']['state'] == 'passed', 'formal_applicability')
        if checks is None:
            formal(f['admission'],reads,statement=statement)
        else:
            _formal(f['admission'],reads,statement=statement,checks=checks)
    else:
        require(f['proof']['applicability'] != 'current', 'unverified_proof_cannot_be_current')
    if status['build'] == 'linked_delivery_owner' or status['visual']['state'] == 'every_page_reviewed':
        require(doc['delivery'] is not None, 'delivery_evidence_missing')
    if status['correspondence']['state'] == 'reviewed':
        require(set((r['path'],r['sha256']) for r in status['correspondence']['evidence']) <=
                set((r['path'],r['sha256']) for r in doc['correspondence']), 'correspondence_status_binding')
    if checks is not None:
        return None
    return {'result_id':value['result_id'],'disposition':disposition,
            'formal_observation':'current' if proof else 'unverified',
            'statement_observation':'current' if f['statement']['state']=='passed' else 'unverified',
            'build_observation':'current' if doc['delivery'] else 'unavailable',
            'statuses':status,'outcome':outcome,'lifecycle':value['lifecycle']}


def dependency_graph(results):
    indexed = {r['result_id']:r for r in results}
    require(len(indexed) == len(results), 'result_id_collision')
    graph = {k:[] for k in indexed}; reverse = {k:[] for k in indexed}
    for row in results:
        for dep in row['dependencies']:
            support = indexed.get(dep['result_id'])
            require(support is not None, 'missing_proof_dependency')
            require(dep['version'] == support['version'] and dep['statement_sha256'] == identity(support['statement']),
                    'changed_dependency_version')
            if dep['kind'] == 'proof_support':
                require(support['lifecycle']['state'] == 'current' and
                        support['statuses']['formal']['proof']['state'] == 'passed' and
                        support['disposition'] in ('formalized_checked','formalized_conditional'),
                        'unsupported_proof_dependency')
                graph[row['result_id']].append(dep['result_id']); reverse[dep['result_id']].append(row['result_id'])
    acyclic(graph,'circular_proof_support')
    return {'proof_dependencies':graph,'proof_dependents':reverse}


def manifest_record(path):
    path = local_path(ROOT / safe_relative(str(path)),regular=True)
    m = shape(load_json(path),'manifest')
    expected = {'path':SCHEMAS['research'][0],'sha256':SCHEMAS['research'][1]}
    require(m['schema'] == expected, 'schema_version_changed')
    root = str(safe_relative(m['root']))
    expected_root = 'Research/Problems/' + m['problem_id']
    require(root == expected_root or root == expected_root + '/migration-v2', 'manifest_root')
    require(path == ROOT/root/'research-manifest.json' and m['results']['path'] == root+'/results.json', 'manifest_path')
    a = owner(m['owner'],writer_paths=[str(path.relative_to(ROOT)),m['results']['path']])
    reads = a['fit']['reads']; exact_refs(m,reads)
    question(m['question'],reads,m['documents'])
    register = leaf(m['results'],'register',reads)
    require((register['problem_id'],register['version']) == (m['problem_id'],m['version']), 'register_identity_version')
    return m, register, reads


def validate(paths):
    all_results, summaries, documents, related = [],[],{},[]
    for path in paths:
        m, register, reads = manifest_record(path)
        indexed = {r['result_id']:r for r in register['results']}
        require(len(indexed) == len(register['results']), 'result_id_collision')
        for doc in m['documents']:
            require(doc['document_id'] not in documents, 'document_id_collision')
            c = composition(doc['composition'],reads)
            require(c['document_id']==doc['document_id'] and c['entrypoint']==doc['entrypoint'] and
                    set(map(identity,doc['fragments'])) <= set(map(identity,c['includes'])), 'document_composition')
            require(doc['entrypoint']['path'].startswith(m['root']+'/'), 'document_entrypoint')
            if doc['delivery']:
                require(doc['delivery']['document_id'] == doc['document_id'], 'document_delivery_identity')
                current_delivery(doc['delivery'],[doc['entrypoint']]+doc['fragments'],reads)
            for r in doc['formal_evidence']:
                formal(r,reads)
            covered = set()
            for r in doc['correspondence']:
                ids = correspondence(r,doc,indexed,reads,accepted=doc['channel']=='accepted_result')
                require(not ids & covered, 'correspondence_duplicate_result'); covered.update(ids)
            if doc['channel'] == 'accepted_result':
                require(doc['delivery'] and doc['correspondence'] and covered ==
                        {k for k,v in indexed.items() if v['document_id']==doc['document_id']}, 'accepted_document_coverage')
            documents[doc['document_id']] = doc
        for row in register['results']:
            require(any(d['document_id']==row['document_id'] for d in m['documents']), 'result_document_owner')
            if row['statement']['kind']=='lean_declaration':
                frozen = target(row['statement']['target'],reads)
                require((frozen['problem_id'],frozen['problem_version'])==(m['problem_id'],m['version']),
                        'formal_problem_version')
            summary = result(row,m['question'],documents[row['document_id']],reads)
            task = task_record(m['owner']['binding'])
            summary['task_observation'] = {'task_id':task['task_id'],'status':task['status'],'revision':task['revision']}
            summaries.append(summary); all_results.append(row)
        if m['related_work']:
            related.append((m['related_work'],reads))
    for ref,reads in related:
        value = leaf(ref,'related_work',reads); exact_refs(value,reads)
        known = {d['document_id'] for d in value['documents']}
        require(len(known)==len(value['documents']) and known <= documents.keys(), 'related_unknown_document')
        for d in value['documents']:
            require(d['source']==documents[d['document_id']]['entrypoint'], 'related_source_mismatch')
        for n in value['notation']:
            require(set(n['documents']) <= known, 'notation_document'); locator(n['definition'],reads)
        for link in value['links']:
            require(link['from_document'] in known and link['to_document'] in known, 'related_link_endpoint')
            for loc in link['contribution_locators']:
                locator(loc,reads)
        for external in value['external_dependencies']:
            require(not external['used_as_support'], 'inaccessible_external_support')
    return {'status':'valid_source_linked_records','schema_version':2,'results':summaries,
            'documents':len(documents),**dependency_graph(all_results),
            'scientific_limit':'Exact metadata and source checks do not establish physical truth.',
            'owner_limit':'Read-only; canonical Task and publication owners are unchanged.'}


# Frozen corpus identities and explicit publication destinations, retained from v1.
FAMILY_OUTPUTS = {'aether-flow-ontology': 'aether-flow-ontology/aether_flow_ontology.pdf', 'aether-flow-consistency': 'aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_consistency.pdf', 'aether-flow-dynamics': 'aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_dynamics.pdf', 'aether-flow-exact-closure-flagship-article': 'aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_exact_closure_flagship_article.pdf', 'aether-flow-exact-closure-note': 'aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_exact_closure_note.pdf', 'aether-flow-exact-closure-sequence-overview': 'aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_exact_closure_sequence_overview.pdf', 'aether-flow-foundations': 'aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_foundations.pdf', 'aether-flow-geometry': 'aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_geometry.pdf', 'aether-flow-relativistic-recovery': 'aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_relativistic_recovery.pdf'}


def validate_family(path):
    relative = safe_relative(str(path))
    path = local_path(ROOT / relative, regular=True)
    family_ref = {'path':str(relative), 'sha256':sha(path)}
    value = shape(load_json(reference(family_ref)), 'family'); exact_refs(value)
    checked = {}
    require(value['schema']=={'path':SCHEMAS['research'][0],'sha256':SCHEMAS['research'][1]}, 'schema_version_changed')
    require(value['root']=='aether-flow-ontology', 'family_root')
    ids, outputs, sources, current = set(),set(),set(),0
    for doc in value['documents']:
        require(doc['document_id'] not in ids and doc['pdf_path'].casefold() not in outputs and
                doc['entrypoint']['path'].casefold() not in sources, 'family_path_collision')
        require(FAMILY_OUTPUTS.get(doc['document_id'])==doc['pdf_path'], 'family_identity_or_destination_changed')
        require(doc['original_pdf']['path']=='Verification/aether-initialization/research-records/original-pdfs/'+doc['document_id']+'.pdf',
                'family_original_pdf_recovery_path')
        ids.add(doc['document_id']); outputs.add(doc['pdf_path'].casefold()); sources.add(doc['entrypoint']['path'].casefold())
        require(doc['entrypoint']['path'].startswith(value['root']+'/') and doc['entrypoint']['path'].endswith('.typ'), 'family_entrypoint')
        require(str(safe_relative(doc['pdf_path'])).startswith(value['root']+'/') and doc['pdf_path'].endswith('.pdf'), 'family_pdf_path')
        span(doc['role_source']); c=composition(doc['composition'])
        require(c['entrypoint']==doc['entrypoint'] and c['document_id']==doc['document_id'], 'family_composition')
        require(doc['original_source']['path'].endswith('.tex') and doc['original_pdf']['path'].endswith('.pdf'), 'family_original_format')
        if doc['current_delivery']:
            require(doc['current_delivery']['document_id']==doc['document_id'], 'family_delivery_document_id')
            _current_delivery(doc['current_delivery'], [doc['entrypoint'], *doc['fragments'],
                              *doc['dependencies']], checked=checked)
            require(sha(local_path(ROOT/doc['pdf_path'],regular=True))==doc['current_delivery']['pdf']['sha256'], 'family_canonical_pdf_binding')
            require(doc['build_status']=='current_compatible_build' and doc['visual_status']=='every_page_reviewed_current', 'family_lifecycle_mismatch')
            current += 1
        else:
            require(doc['build_status']!='current_compatible_build' and doc['visual_status']!='every_page_reviewed_current', 'family_lifecycle_mismatch')
    require(ids==set(FAMILY_OUTPUTS), 'family_source_coverage')
    span(value['overlap']['source'])
    reference(family_ref)
    for _, pointer, manifest, record in checked.values():
        for ref in (pointer, manifest, record):
            reference(ref)
    for doc in value['documents']:
        if doc['current_delivery']:
            require(sha(local_path(ROOT / doc['pdf_path'], regular=True)) == doc['current_delivery']['pdf']['sha256'],
                    'family_canonical_pdf_binding')
    return {'status':'valid_current_family_inventory' if current==len(ids) else 'valid_draft_family_inventory',
            'schema_version':2,'documents':len(ids),'current_deliveries':current}


def artifact_manifest(path, binding, *, writing=True, admission=None):
    scope = admitted_scope(binding) if writing else retained_scope(binding,{k:admission[k] for k in ('path','sha256')})
    path = local_path(path,regular=True); require(path.is_relative_to(scope), 'manifest_owner_scope')
    value = shape(load_json(path),'artifact_manifest',artifact=True)
    require(value['owner']==binding, 'manifest_schema_or_owner')
    destination = local_path(ROOT/safe_relative(value['delivery_root']))
    require(destination.is_relative_to(scope) and destination!=scope, 'delivery_owner_scope')
    task = task_record(binding, None if writing else {k:admission[k] for k in ('path','sha256')})
    reads = task['orchestration']['assignments'][binding['assignment']]['fit']['reads']
    exact_refs(value,reads)
    roots=[local_path(ROOT/safe_relative(r)) for r in value['research_roots']]
    require(all(p.is_dir() and any(p.is_relative_to(ROOT/r) for r in reads) for p in roots), 'research_inventory_scope')
    ids,outputs,canonical,represented=set(),set(),set(),set()
    for doc in value['documents']:
        require(doc['owner']==binding['assignment'] and doc['id'].casefold() not in ids, 'document_owner_or_collision')
        ids.add(doc['id'].casefold())
        require(str(safe_relative(doc['expected_pdf']))=='documents/'+doc['id']+'/document.pdf' and
                doc['expected_pdf'].casefold() not in outputs, 'pdf_collision_or_path')
        outputs.add(doc['expected_pdf'].casefold())
        dest=str(safe_relative(doc['canonical_pdf'])); require(dest.endswith('.pdf') and dest.casefold() not in canonical,'canonical_pdf_path')
        canonical.add(dest.casefold()); logical={}
        for dep in doc['dependencies']:
            name=str(safe_relative(dep['logical_path']))
            require(name.casefold() not in logical,'dependency_alias'); logical[name.casefold()]=dep
            require(not name.endswith(('.tex','.sty','.cls','.bbl','.aux')), 'native_dependency_format')
            represented.add(dep['source']['path'])
        require(doc['entrypoint'].endswith('.typ') and doc['entrypoint'].casefold() in logical and
                logical[doc['entrypoint'].casefold()]['role']=='source', 'entrypoint')
        require(all(f.casefold() in logical and logical[f.casefold()]['role']=='include' for f in doc['fragments']), 'fragments')
        c=composition(doc['composition'],reads)
        require(c['document_id']==doc['id'] and c['entrypoint']==logical[doc['entrypoint'].casefold()]['source'], 'artifact_composition')
        declared={identity(d['source']) for d in doc['dependencies']}
        require(all(identity(r) in declared for r in refs(c)), 'composition_dependency_coverage')
        if doc['bibliography']:
            require(all(b.casefold() in logical and logical[b.casefold()]['role']=='bibliography'
                        for b in doc['bibliography']['databases']), 'bibliography_dependency')
        for r in doc['formal_evidence']:
            require(identity(r) in declared,'formal_dependency_missing'); formal(r,reads)
        for r in doc['correspondence_refs']:
            require(identity(r) in declared,'correspondence_dependency_missing')
            leaf(r,'correspondence',reads)
        if doc['channel']=='accepted_result':
            require(doc['correspondence_refs'], 'accepted_correspondence_missing')
    for row in value['excluded']:
        require(row['source']['path'] not in represented,'exclusion_overlap')
        represented.add(row['source']['path'])
    for root in roots:
        for p in root.rglob('*.typ'):
            if any(part in ('.lake','candidates','staging','historical') for part in p.relative_to(root).parts):
                continue
            require(str(local_path(p,regular=True).relative_to(ROOT)) in represented,'unrepresented_research_typst')
    return value,scope
