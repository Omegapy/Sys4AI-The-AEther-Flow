#!/usr/bin/env python3
"""Prepare source-linked inputs and read existing Task gates; never mutate owners."""
from __future__ import annotations

import argparse
import base64
import copy
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
import time

from source_records import ROOT, local_path, freshness, safe_relative, sha, load_json
from validate_research import RecordError, reference, require, record_version

sys.path.insert(0, str(ROOT / '.agents/skills/collaborate/scripts'))
from collaboration_task import Context


def context(binding, policy):
    return Context(ROOT, binding['task_path'], binding['assignment'], binding['actor'],
                   binding['execution'], binding['generation'], policy)


def source_ref(path):
    path = local_path(path, regular=True)
    return {'path':str(path.relative_to(ROOT)), 'sha256':sha(path)}


def scoped_reference(c, ref):
    require(c.scope(ref['path']), 'research_input_read_scope')
    return reference(ref, c.a['fit']['reads'])


def scoped_path_ref(c, raw):
    relative = str(safe_relative(raw))
    require(c.scope(relative), 'research_input_read_scope')
    return source_ref(ROOT / relative)


def normalize_intake(request):
    kind = request.get('request_kind')
    if kind in ('question', 'status'):
        return {'disposition':'read_only_prompt', 'execution_selected':False,
                'request':copy.deepcopy(request)}
    required = {'request_kind','problem_id','problem_version','document_id','original',
                'interpreted','outcome','audience','assumptions','allowed_methods',
                'allowed_sources','constraints','success_criteria','question'}
    require(kind == 'explicit_research' and set(request) == required, 'research_intake_fields')
    require(request['outcome'] in ('proof','disproof','construction','exact_value','approximation',
                                  'algorithm','classification','explanation','bounded_investigation',
                                  'verified_derivation','counterexample_to_entailment',
                                  'scoped_obstruction','unresolved_search'),
            'research_outcome')
    for key in ('problem_id','problem_version','document_id','audience'):
        require(isinstance(request[key], str) and bool(request[key].strip()), 'research_intake_context')
    for key in ('assumptions','allowed_methods','allowed_sources','constraints','success_criteria'):
        require(isinstance(request[key], list) and bool(request[key]), 'research_intake_boundary')
    return {'disposition':'prepared_for_existing_Task_owner', 'execution_selected':False,
            'success_boundary':'proof_required' if request['outcome'] == 'proof' else request['outcome'],
            'request':copy.deepcopy(request)}


def version_link(expected, current):
    """Domain packet consistency only; native candidate/review eligibility stays owned."""
    fields = {'baseline','round','problem_version','candidate_ref','dependency_refs','review_target'}
    require(set(expected) == fields and set(current) == fields, 'research_version_fields')
    require(type(current['round']) is int and current['round'] >= 1 and
            re.fullmatch(r'[0-9a-f]{64}', current['baseline']) is not None,
            'research_version_identity')
    require(expected == current, 'research_version_stale')
    return {'status':'exact_domain_versions_match', 'canonical_eligibility':'existing_Task_gates_required'}


def prepare_packet(c, request, manifest_path):
    c.current()
    intake = normalize_intake(request)
    if intake['disposition'] == 'read_only_prompt':
        return intake
    manifest_ref = scoped_path_ref(c,manifest_path)
    manifest = read_manifest(manifest_ref, c.a['fit']['reads'])
    version = record_version(manifest)
    require((request['problem_id'],request['problem_version']) ==
            (manifest['problem_id'],manifest['version']), 'research_problem_version')
    doc = next((d for d in manifest['documents'] if d['document_id'] == request['document_id']), None)
    require(doc is not None, 'research_intake_document')
    doc = {**doc, 'problem_root':manifest['root']}
    require(request['question'] == manifest['question'], 'research_question_version')
    require(request['original'] == request['question']['original'] and
            request['interpreted'] == request['question']['interpreted'] and
            request['assumptions'] == [r['statement'] for r in request['question']['source_assumptions']],
            'research_intake_question_mismatch')
    if version in (2, 3):
        from records_v2 import question, span, locator, shape
        if version == 2:
            shape(manifest, 'manifest')
        question(request['question'], c.a['fit']['reads'], manifest['documents'])
        span(request['original'], c.a['fit']['reads'])
        for loc in [request['interpreted']] + request['assumptions']:
            locator(loc, c.a['fit']['reads'])
    else:
        raise RecordError('historical_v1_not_active')
    for ref in request['allowed_sources']:
        scoped_reference(c, ref)
    st = c.call('current_subtask', c.a['subtask_id'], c.task, c.root, c.folder)
    c.call('require_input_packet', c.a, c.task, c.root, c.folder)
    refs = copy.deepcopy(c.a['context']) + [manifest_ref,manifest['results']]
    refs += [doc['entrypoint']] + doc['fragments'] + request['allowed_sources']
    for ref in refs:
        scoped_reference(c, ref)
    role_refs = [{'path':c.a['role'][p], 'sha256':c.a['role'][h]} for p,h in
                 (('agents_path','agents_sha256'),('role_path','role_sha256'))]
    skills = [scoped_path_ref(c,'.agents/skills/' + name + '/SKILL.md') for name in
              ('task','agent-task','communication','communication-physics-writing','collaborate')]
    dependencies = [doc['entrypoint']] + doc['fragments']
    versions = {'baseline':st['digest'],'round':st['round'],'problem_version':manifest['version'],
                'candidate_ref':None,'dependency_refs':dependencies,'review_target':None}
    version_link(versions, versions)
    frozen = frozen_context(manifest, doc, c.a['fit']['reads'])
    for ref in frozen_references(frozen):
        scoped_reference(c, ref)
    c.current()
    return {'schema_version':version,'intake':intake,
            'research_manifest':manifest_ref, 'document_id':doc['document_id'], 'frozen_context':frozen,
            'canonical_task':{'task_id':c.task['task_id'],'path':c.task_path,
                              'execution':c.o['execution_id'],'generation':c.o['generation']},
            'assignment':{'assignment_id':c.assignment,'function':c.a['function'],
                          'baseline':st['digest'],'round':st['round'],'role':role_refs,
                          'settings':copy.deepcopy(c.a['settings']),
                          'allowed_reads':copy.deepcopy(c.a['fit']['reads']),
                          'allowed_writes':copy.deepcopy(c.a['fit']['writes'])},
            'required_skills':skills,'input_refs':list({(r['path'],r['sha256']):r for r in refs}.values()),
            'domain_versions':versions,
            'owner_handoff':'Register this exact packet through artifact.register and bind its ordinary path/hash through baseline.inputs/assignment.context or assignment.inputs before the permitted native wake. No owner operation is performed here.'}


def frozen_references(value):
    from records_v2 import refs
    return list(refs(value))


def read_manifest(manifest_ref, reads):
    from edition_records import _read_ref, schema_ref, shape

    manifest = _read_ref(manifest_ref, reads)
    if record_version(manifest) == 3:
        shape(manifest, 'research_manifest', family='research')
        require(manifest['schema'] == schema_ref('research'), 'schema_version_changed')
    return manifest


def frozen_context(manifest, doc, reads):
    """One source-derived packet, shared unchanged by intake, chain and assembly."""
    version = record_version(manifest) if 'schema_version' in manifest else 2
    require(version in (2, 3), 'historical_v1_not_active')
    packet = _formal_context(manifest, doc, reads)
    if version == 3:
        packet['source_recovery'] = _recovery_plan(manifest, doc, reads, verify_explanation=True)
    return packet


def _formal_context(manifest, doc, reads):
    from records_v2 import leaf, target, refs, identity, composition
    composition(doc['composition'], reads)
    register = leaf(manifest['results'], 'register', reads)
    require((register['problem_id'],register['version']) ==
            (manifest['problem_id'],manifest['version']), 'register_identity_version')
    targets, dependency_refs = {}, {}
    selected = [r for r in register['results'] if r['document_id'] == doc['document_id']]
    for result in selected:
        statement = result['statement']
        if statement['kind'] == 'lean_declaration':
            targets[identity(statement['target'])] = statement['target']
    for ref in doc['formal_evidence']:
        check = leaf(ref,'formal_check',reads)
        frozen = target(check['target'],reads)
        same_problem = (frozen['problem_id'],frozen['problem_version']) == (manifest['problem_id'],manifest['version'])
        same_question = load_json(reference(frozen['question'],reads)) == manifest['question']
        if same_problem and same_question:
            targets[identity(check['target'])] = check['target']
        else:
            dependency_refs[identity(ref)] = ref
            dependency_refs[identity(check['target'])] = check['target']

    def supporting_locators(value):
        if isinstance(value, dict):
            if value.get('kind') == 'lean_declaration':
                from records_v2 import locator
                locator(value, reads)
                for ref in refs(value):
                    dependency_refs[identity(ref)] = ref
            for child in value.values():
                supporting_locators(child)
        elif isinstance(value, list):
            for child in value:
                supporting_locators(child)
    supporting_locators(manifest['question'])
    for result in selected:
        supporting_locators(result['assumptions'])
        supporting_locators(result['support'])
    for ref in targets.values():
        frozen = target(ref,reads)
        require((frozen['problem_id'],frozen['problem_version']) ==
                (manifest['problem_id'],manifest['version']), 'packet_target_problem')
        require(load_json(reference(frozen['question'],reads)) == manifest['question'], 'packet_target_question')
    packet = {'targets':list(targets.values()),
              'dependency_refs':list(dependency_refs.values()),
              'assumptions':[a['statement'] for a in manifest['question']['source_assumptions']],
              'structural_premises':[a['statement'] for a in manifest['question']['source_to_target']['structural_premises']],
              'additions':copy.deepcopy(manifest['question']['additions']),
              'mode':manifest['question']['mode'],'composition':doc['composition'],
              'correspondence':copy.deepcopy(doc['correspondence']),
              'formal_evidence':copy.deepcopy(doc['formal_evidence'])}
    for ref in refs(packet):
        reference(ref,reads)
    return packet


RECOVERY_TABLES = (
    'modules', 'ordered_parts', 'definitions', 'assumptions', 'notation',
    'established_results', 'open_obligations', 'review_defects', 'completed_units', 'pending_units',
)
WINDOW_SECONDS = 300
WINDOW_BYTES = 128 << 20
SOURCE_CHUNK_BYTES = 16_384


def _recovery_plan(manifest, doc, reads, *, verify_explanation=False):
    import edition_records as ed
    from records_v2 import leaf, refs

    subject = doc['composition']
    explanation = (ed.inspect_explanation(doc['explanation'], subject, reads) if verify_explanation
                   else ed.read_record(doc['explanation'], 'explanation', reads, family='research'))
    require(explanation['logical_composition'] == subject
            and ed._read_ref(explanation['question'], reads) == manifest['question'],
            'edition_question_binding')
    anchor = explanation['continuation']
    continuation = ed.read_record(anchor, 'continuation', reads)
    require(continuation['subject'] == subject and all(
        continuation[field] == explanation[field] for field in ('question', 'reader_profile')),
        'edition_continuation_binding')
    profile = ed.read_record(explanation['reader_profile'], 'reader_profile', reads, family='research')
    tables = {field: continuation[field] for field in RECOVERY_TABLES}
    tables.update(prerequisites=profile['prerequisites'], decisions=explanation['decisions'],
                  companions=explanation['companions'])
    composition = leaf(subject, 'composition', reads)
    direct = [explanation['question'], explanation['reader_profile'], doc['explanation'], anchor,
              manifest['results'], subject, doc['entrypoint'], *doc['fragments'],
              *doc['formal_evidence'], *doc['correspondence'], *refs(composition),
              *refs(manifest['question'])]
    require(composition['entrypoint'] == doc['entrypoint']
            and all(ref in composition['includes'] for ref in doc['fragments']),
            'document_composition')
    return {
        'subject': subject, 'continuation': anchor, 'question': explanation['question'],
        'reader_profile': explanation['reader_profile'], 'argument_map': explanation['argument_map'],
        'correspondence_map': explanation['correspondence'], 'content_map': explanation['content_map'],
        'source_tables': tables,
        'direct_sources': list({(ref['path'], ref['sha256']): ref for ref in direct}.values()),
        'next_operation': continuation['next_operation'],
    }


def _bound_recovery(c, packet_ref):
    import edition_records as ed

    c.current()
    c.call('require_input_packet', c.a, c.task, c.root, c.folder)
    require(packet_ref in c.a['context'], 'continuation_packet_not_bound')
    reads = c.a['fit']['reads']
    packet = ed._read_ref(packet_ref, reads)
    require(record_version(packet) == 3, 'packet_version')
    manifest = read_manifest(packet['research_manifest'], reads)
    require(record_version(manifest) == 3, 'packet_version')
    doc = next((doc for doc in manifest['documents'] if doc['document_id'] == packet['document_id']), None)
    require(doc is not None, 'packet_document')
    recovery = _recovery_plan(manifest, doc, reads)
    require(recovery == packet['frozen_context']['source_recovery'], 'packet_frozen_context_changed')
    return recovery


def _source_bytes(c, ref, available, deadline, *, offset=None):
    """Observe one confined file and optionally capture one bounded byte range."""
    from edition_records import _checked_ref

    path = _checked_ref(ref, c.a['fit']['reads'])
    c_scope = c.orch
    digest = hashlib.sha256()
    count = 0
    excerpt = bytearray()
    with c_scope._open_family_file(c.root, path) as fd:
        before = os.fstat(fd)
        require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1, 'continuation_source_type')
        require(before.st_size <= available, 'continuation_source_window_budget')
        require(offset is None or (type(offset) is int and 0 <= offset <= before.st_size),
                'continuation_source_offset')
        while True:
            require(time.monotonic() < deadline, 'continuation_source_window_timeout')
            data = os.read(fd, min(65536, available - count + 1))
            if not data:
                break
            digest.update(data)
            if offset is not None:
                start = max(count, offset)
                end = min(count + len(data), offset + SOURCE_CHUNK_BYTES)
                if start < end:
                    excerpt.extend(data[start - count:end - count])
            count += len(data)
            require(count <= available, 'continuation_source_window_budget')
        with c_scope._open_family_file(c.root, path) as current:
            identity = c_scope._family_identity
            require(count == before.st_size and identity(before) == identity(os.fstat(fd))
                    == identity(os.fstat(current)), 'continuation_source_changed_during_read')
    require(digest.hexdigest() == ref['sha256'], 'changed_reference:' + path)
    return count, bytes(excerpt)


def _window_rows(packet_ref, recovery, section, first, reads):
    import edition_records as ed

    require(type(first) is int and first >= 1, 'continuation_cursor_position')
    if section == 'direct_sources':
        sources = recovery['direct_sources']
        require(first <= max(1, len(sources)), 'continuation_cursor_position')
        rows = [{'position': i, 'source': ref}
                for i, ref in enumerate(sources[first-1:first-1+ed.WINDOW_ITEMS], first)]
        return rows, len(sources)
    require(section in recovery['source_tables'], 'continuation_section')
    table = recovery['source_tables'][section]
    binding = ed._record_binding(packet_ref)
    table_cursor = None if first == 1 else {
        'root_ref': table, 'expected_current': binding, 'next_position': first,
    }
    page = ed.read_table(table, binding, cursor=table_cursor, reads=reads,
                         row_kind='source', subject=recovery['subject'])
    require(page['total'] or section not in ('modules', 'ordered_parts'),
            'continuation_required_table_empty:' + section)
    return page['records'], page['total']


def _source_window(c, packet_ref, recovery, section, cursor=None):
    from edition_records import WINDOW_BYTES as RESULT_BYTES, _encode

    binding = {'packet': packet_ref, 'section': section, 'assignment': c.assignment,
               'execution': c.o['execution_id'], 'generation': c.o['generation'],
               'baseline': c.a['baseline'], 'round': c.a['round']}
    first = 1
    if cursor is not None:
        require(isinstance(cursor, dict) and set(cursor) == {*binding, 'next_position'}
                and all(cursor[key] == value for key, value in binding.items()),
                'continuation_stale_cursor')
        first = cursor['next_position']
    opened = []
    try:
        rows, total = _window_rows(packet_ref, recovery, section, first, c.a['fit']['reads'])
    except (ValueError, OSError, c.orch.OrchestrationError) as exc:
        return {'first': first, 'total': None, 'opened': opened, 'status': 'blocked',
                'next': {**binding, 'next_position': first},
                'blocked': {'position': first, 'code': str(getattr(exc, 'code', exc))[:1024]}}
    remaining, deadline = WINDOW_BYTES, time.monotonic() + WINDOW_SECONDS

    def response(items, blocked=None):
        next_position = first + len(items)
        next_cursor = {**binding, 'next_position': next_position} if next_position <= total else None
        return {'first': first, 'total': total, 'opened': items, 'blocked': blocked,
                'next': next_cursor,
                'status': 'blocked' if blocked else 'pending' if next_cursor else 'window_end'}

    for row in rows:
        try:
            size, _ = _source_bytes(c, row['source'], remaining, deadline)
        except (ValueError, OSError, c.orch.OrchestrationError) as exc:
            if opened and str(exc) in ('continuation_source_window_budget',
                                       'continuation_source_window_timeout'):
                break
            blocked = {'position': row['position'], 'code': str(getattr(exc, 'code', exc))[:1024]}
            if len(_encode(response(opened, {**blocked, 'source': row['source']}))) < RESULT_BYTES:
                blocked['source'] = row['source']
            result = response(opened, blocked)
            if len(_encode(result)) >= RESULT_BYTES and opened:
                break
            return result
        proposed = [*opened, {**row, 'bytes': size}]
        if len(_encode(response(proposed))) >= RESULT_BYTES:
            if not opened:
                return response([], {'position': first, 'code': 'continuation_source_row_too_large'})
            break
        opened = proposed
        remaining -= size
    return response(opened)


def continuation_window(c, packet_ref, section, *, cursor=None):
    """Open actual current files in one bounded table window, with an exact pending address."""
    recovery = _bound_recovery(c, packet_ref)
    result = _source_window(c, packet_ref, recovery, section, cursor)
    c.current()
    return result


def continuation_source(c, packet_ref, section, position, *, offset=0):
    """Return an actual exact source chunk for one selected source in the bound packet."""
    recovery = _bound_recovery(c, packet_ref)
    rows, _ = _window_rows(packet_ref, recovery, section, position, c.a['fit']['reads'])
    require(rows and rows[0]['position'] == position, 'continuation_source_position')
    ref = rows[0]['source']
    size, content = _source_bytes(c, ref, WINDOW_BYTES, time.monotonic() + WINDOW_SECONDS, offset=offset)
    c.current()
    end = offset + len(content)
    return {'source': ref, 'position': position, 'bytes': size, 'offset': offset,
            'base64': base64.b64encode(content).decode('ascii'),
            'next_offset': end if end < size else None}


def _complete_sources(c, anchor, recovery):
    """Prove coverage from the first position, independently of any caller cursor."""
    counts = {}
    for section in ('direct_sources', *recovery['source_tables']):
        cursor, count = None, 0
        while True:
            page = _source_window(c, anchor, recovery, section, cursor)
            require(page['first'] == count + 1, 'continuation_incomplete:' + section)
            if page['blocked']:
                pending = page['blocked']
                raise RecordError(f'continuation_pending:{section}:{pending["position"]}:{pending["code"]}')
            count += len(page['opened'])
            cursor = page['next']
            if cursor is None:
                require(count == page['total'], 'continuation_incomplete:' + section)
                break
            c.current()
        counts[section] = count
    return counts


def dependency_impact(c, previous, current):
    """Compare exact typed dependency graphs. Unaffected evidence still needs its owner check."""
    from collections import defaultdict, deque
    from edition_records import _checked_ref, iter_rows

    c.current()
    reads = c.a['fit']['reads']

    def read_graph(selection):
        require(isinstance(selection, dict) and set(selection) == {'table', 'binding', 'subject'},
                'continuation_dependency_selection')
        refs, rows, consumers = {}, set(), set()
        for row in iter_rows(selection['table'], selection['binding'], reads=reads,
                             row_kind='dependency', subject=selection['subject']):
            dependency, consumer = row['dependency'], row['consumer']
            first, second = (_checked_ref(ref, reads) for ref in (dependency, consumer))
            require(first.casefold() != second.casefold(), 'edition_self_dependency')
            for ref in (dependency, consumer):
                require(refs.setdefault(ref['path'].casefold(), ref) == ref, 'edition_dependency_version')
            edge = (first, second, row['kind'])
            require(edge not in rows, 'continuation_dependency_duplicate')
            rows.add(edge)
            consumers.add((row['kind'], second))
        return refs, rows, consumers

    old, before, was_consumer = read_graph(previous)
    new, after, is_consumer = read_graph(current)
    for ref in new.values():
        _source_bytes(c, ref, WINDOW_BYTES, time.monotonic() + WINDOW_SECONDS)
    selected_paths = set(old) | set(new)
    changed = {key for key in selected_paths if old.get(key) != new.get(key)}
    edges = defaultdict(set)
    for first, second, kind in before | after:
        edges[first.casefold()].add((kind, second))
    affected = {(kind, second) for _, second, kind in before ^ after}
    pending = deque(changed | {path.casefold() for _, path in affected})
    visited = set()
    while pending:
        dependency = pending.popleft()
        if dependency in visited:
            continue
        visited.add(dependency)
        for kind, path in edges[dependency]:
            affected.add((kind, path))
            pending.append(path.casefold())
    affected |= {item for item in was_consumer | is_consumer if item[1].casefold() in changed}
    c.current()
    return {
        'changed': [{'before': old.get(path), 'after': new.get(path)} for path in sorted(changed)],
        'affected': [{'kind': kind, 'before': old.get(path.casefold()), 'after': new.get(path.casefold())}
                     for kind, path in sorted(affected)],
        'unaffected': [{'kind': kind, 'ref': new[path.casefold()]}
                       for kind, path in sorted((was_consumer & is_consumer) - affected)],
        'scope': 'Declared dependency closure. The evidence owner checks context and admission before reuse.',
    }


def bound_frozen_contexts(c):
    """Read only exact packets already bound by the canonical Task owner."""
    contexts = []
    for ref in c.a['context']:
        path = scoped_reference(c,ref)
        if path.suffix != '.json' or path.stat().st_size > 250000:
            continue
        packet = load_json(path)
        if not isinstance(packet,dict) or 'frozen_context' not in packet:
            continue
        require(type(packet.get('schema_version')) is int and packet['schema_version'] in (2, 3),
                'packet_version')
        manifest = read_manifest(packet['research_manifest'], c.a['fit']['reads'])
        require(record_version(manifest) == packet['schema_version'], 'packet_version')
        doc = next((d for d in manifest['documents'] if d['document_id']==packet['document_id']),None)
        require(doc is not None, 'packet_document')
        current = frozen_context(manifest,doc,c.a['fit']['reads'])
        require(current==packet['frozen_context'], 'packet_frozen_context_changed')
        checked = {'packet':ref,'research_manifest':packet['research_manifest'],
                   'document_id':doc['document_id'],'frozen_context':current}
        if packet['schema_version'] == 3:
            checked['opened_source_counts'] = _complete_sources(c, ref, current['source_recovery'])
        contexts.append(checked)
    return contexts


def artifact_ref(c, artifact_id):
    row = c.o['artifacts'][artifact_id]
    ref = {'path':str(Path(c.task_path).parent / row['path']), 'sha256':row['sha256']}
    scoped_reference(c, ref)
    c.call('evidence_current', artifact_id, c.folder)
    return ref


def current_target(c, kind, identity):
    """Read exact owner decisions, never accept a claim from domain metadata."""
    require(kind in ('candidate','synthesis','acceptance'), 'research_target_kind')
    collection = {'candidate':'candidates','synthesis':'syntheses','acceptance':'acceptances'}[kind]
    require(identity in c.o[collection], 'research_target_missing')
    row = c.o[collection][identity]
    if kind == 'candidate' and c.a['function'] == 'reviewer':
        slot = next(s for s in c.o['subtasks'][c.a['subtask_id']]['baseline']['slots']
                    if s['slot'] == c.a['slot'])
        require(c.o['assignments'][row['assignment_id']]['slot'] == slot['solver_slot'],
                'research_reviewer_mapping')
    if kind == 'acceptance':
        require(c.manager or (c.a['function'] == 'implementer' and c.a['acceptance_id'] == identity),
                'research_acceptance_reader')
        source = c.o['syntheses'][row['synthesis_id']]
        artifact_ref(c, source['artifact_id'])
    else:
        require(c.manager or row['assignment_id'] == c.assignment or
                (c.a['function'] in ('reviewer','senior','implementer') and
                 artifact_ref(c,row['artifact_id']) in c.a['context']), 'research_target_reader')
        artifact_ref(c, row['artifact_id'])
    checked = c.call(kind + '_current', identity, c.task, c.root, c.folder)
    c.current()
    return {'kind':kind,'identity':identity,'baseline':checked['baseline'],'round':checked['round'],
            'producer':checked['assignment_id'],'canonical_writer':c.o['writer'],
            'artifact':artifact_ref(c,checked['artifact_id']),
            'decision_limit':'Canonical eligibility is separate from scientific validity.'}


def workflow_chain(c, subtask_id=None):
    sid = subtask_id or c.a['subtask_id']
    require(sid is not None and (c.manager or sid == c.a['subtask_id']),
            'research_subtask_selection')
    st = c.call('current_subtask', sid, c.task, c.root, c.folder)
    c.call('require_input_packet', c.a, c.task, c.root, c.folder)
    candidates, reviews = [], []
    if st['baseline']['category'] != 'generic':
        require(c.manager or c.a['function'] == 'senior', 'research_chain_reader')
        ids = c.call('candidate_set', sid, c.task, c.root, c.folder)
        candidates = [current_target(c,'candidate',cid) for cid in ids]
        review_ids = c.call('review_set', sid, ids, c.root, c.folder)
        reviews = [{'review_id':rid,'candidate_id':c.o['reviews'][rid]['candidate_id'],
                    'baseline':c.o['reviews'][rid]['baseline'],'round':c.o['reviews'][rid]['round'],
                    'evidence':artifact_ref(c,c.o['reviews'][rid]['findings'])} for rid in review_ids]
    conflicts = [{'conflict_id':cid,'baseline':c.o['conflicts'][cid]['baseline'],
                  'round':c.o['conflicts'][cid]['round'],
                  'explanation':artifact_ref(c,c.o['conflicts'][cid]['explanation'])}
                 for cid in st['active_conflicts']]
    c.current()
    return {'subtask_id':sid,'category':st['baseline']['category'],'baseline':st['digest'],
            'round':st['round'],'input_refs':copy.deepcopy(st['baseline']['inputs']),
            'candidates':candidates,'reviews':reviews,'conflicts':conflicts,
            'canonical_writer':c.o['writer'],'owner_mutated':False,
            'frozen_contexts':bound_frozen_contexts(c)}


def retained_assembly(c, manifest_path, document_id, result_id):
    require(result_id in c.o['results'], 'research_result_missing')
    result = c.o['results'][result_id]
    c.call('result_current', result, c.task, c.root, c.folder)
    sid = c.o['assignments'][result['assignment_id']]['subtask_id']
    verified = c.call('verified_current', sid, c.task, c.root, c.folder)
    require(verified['result_id'] == result_id, 'research_result_not_current_verified')
    manifest_ref = scoped_path_ref(c, manifest_path)
    manifest = read_manifest(manifest_ref, c.a['fit']['reads'])
    doc = next((d for d in manifest['documents'] if d['document_id'] == document_id), None)
    require(doc is not None, 'research_assembly_document')
    version = record_version(manifest)
    require(version in (2, 3), 'historical_v1_not_active')
    from records_v2 import owner
    owner(manifest['owner'])
    require(manifest['owner']['binding']['task_path']==c.task_path, 'research_assembly_task')
    frozen = frozen_context(manifest,doc,c.a['fit']['reads'])
    require(manifest['owner']['binding']['assignment']==result['assignment_id'], 'research_assembly_producer')
    if version == 3:
        return _edition_assembly(c, manifest_ref, doc, frozen, result, sid)
    if doc['delivery'] is None:
        require(doc['channel']=='research_draft', 'accepted_delivery_missing')
        c.current()
        return {'mode':'reference_origin_sources', 'canonical_result_id':result_id,
                'producer_assignment':result['assignment_id'], 'source_refs':[doc['entrypoint']]+doc['fragments'],
                'frozen_context':frozen, 'PDF':None, 'build_observation':'unavailable',
                'materialization':'none; draft sources remain with their original owner'}
    delivery = doc['delivery']; record = load_json(scoped_reference(c,delivery['record']))
    require(record['owner']['assignment'] == result['assignment_id'], 'research_assembly_producer')
    observed = freshness(scoped_reference(c,delivery['manifest']), record['owner'], checkpoint='final_delivery')
    require(observed['status'] == 'current' and observed['record']['sha256'] == delivery['record']['sha256'],
            'research_assembly_delivery_stale')
    built = next((d for d in record['documents'] if d['id'] == delivery['document_id']), None)
    require(built is not None and doc['document_id'] == delivery['document_id'],
            'research_assembly_document_binding')
    require(all(any(item['path'] == source['path'] and item['sha256'] == source['sha256']
                    for source in built['sources']) for item in [doc['entrypoint']] + doc['fragments']),
            'research_assembly_source_binding')
    require(delivery['pdf'] in [{'path':p['path'],'sha256':p['sha256']} for p in built['outputs']],
            'research_assembly_PDF_binding')
    for ref in [doc['entrypoint']] + doc['fragments'] + [delivery['pdf']]:
        scoped_reference(c,ref)
    c.current()
    return {'mode':'reference_origin_sources','producer_assignment':result['assignment_id'],
            'producer_native_id':c.o['assignments'][result['assignment_id']]['native_id'],
            'canonical_result_id':result_id,'baseline':result['baseline'],'round':result['round'],
            'manager_verification':{'subtask_id':sid,'result_id':verified['result_id']},
            'source_refs':[doc['entrypoint']] + doc['fragments'],'PDF':delivery['pdf'],
            'build_record':delivery['record'],'build_observation':'current','frozen_context':frozen,
            'materialization':'none; canonical source and shared fragment are referenced without copies',
            'scientific_limit':'Existing argument/review statuses remain authoritative; build/Task approval supplies no proof certificate.'}


def _edition_assembly(c, manifest_ref, doc, frozen, result, sid):
    import edition_records as ed
    from records_v2 import composition

    reads = c.a['fit']['reads']
    recovery = frozen['source_recovery']
    opened = _complete_sources(c, manifest_ref, recovery)
    edition = doc['edition']
    pdf, parts = None, None
    if edition is None:
        require(doc['channel'] == 'research_draft', 'accepted_edition_missing')
    else:
        published, manifest, pdf = ed.inspect_publication(
            edition, 'research_pilot', doc['document_id'], reads)
        require(manifest['logical_composition'] == doc['composition']
                and manifest['explanation'] == doc['explanation'], 'research_edition_content_binding')
        accepted = ed.read_record(published['accepted_edition'], 'accepted_edition', reads)
        original = accepted['manifest']
        declared = ed.iter_rows(manifest['parts'], ed._record_binding(original), reads=reads,
                                row_kind='part', subject=doc['composition'], required=True)
        recovered = ed.iter_rows(recovery['source_tables']['ordered_parts'],
                                 ed._record_binding(manifest_ref), reads=reads,
                                 row_kind='source', subject=doc['composition'], required=True)
        for part, source in ed._joined_rows(declared, recovered, 'research_edition_part_coverage'):
            require(composition(part['composition'], reads)['entrypoint'] == source['source'],
                    'research_edition_part_source')
        observed = freshness(scoped_reference(c, original), published['owner'],
                             checkpoint='final_delivery', record_path=scoped_reference(c, edition))
        require(observed['status'] == 'current' and observed['record'] == edition,
                'research_edition_not_current:' + observed.get('code', 'not_current'))
        parts = published['installed_parts']
    c.current()
    return {'mode':'reference_origin_sources', 'schema_version':3,
            'canonical_result_id':result['result_id'], 'producer_assignment':result['assignment_id'],
            'producer_native_id':c.o['assignments'][result['assignment_id']]['native_id'],
            'baseline':result['baseline'], 'round':result['round'],
            'manager_verification':{'subtask_id':sid, 'result_id':result['result_id']},
            'source_refs':[doc['entrypoint'], *doc['fragments']], 'frozen_context':frozen,
            'opened_source_counts':opened, 'PDF':pdf, 'ordered_pdfs':parts, 'published_edition':edition,
            'build_observation':'current' if edition is not None else 'unavailable',
            'materialization':'reference original editable and delivery sources',
            'scientific_limit':'Existing argument and review evidence retains its own scope.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=('intake','chain','assembly','resume','source','impact'))
    parser.add_argument('--binding-json'); parser.add_argument('--policy-json')
    parser.add_argument('--request'); parser.add_argument('--manifest')
    parser.add_argument('--document'); parser.add_argument('--result'); parser.add_argument('--subtask')
    parser.add_argument('--packet'); parser.add_argument('--section'); parser.add_argument('--cursor-json')
    parser.add_argument('--position', type=int); parser.add_argument('--offset', type=int, default=0)
    args = parser.parse_args()
    try:
        c = context(json.loads(args.binding_json),json.loads(args.policy_json)) if args.binding_json else None
        if args.operation == 'intake':
            if c:
                require(c.scope(str(safe_relative(args.request))), 'research_input_read_scope')
            request = load_json(local_path(ROOT/safe_relative(args.request),regular=True))
            result = prepare_packet(c,request,args.manifest) if c else normalize_intake(request)
        else:
            require(c is not None,'research_current_owner_context_required')
            if args.operation == 'chain':
                result = workflow_chain(c, args.subtask)
            elif args.operation == 'assembly':
                result = retained_assembly(c, args.manifest, args.document, args.result)
            elif args.operation == 'impact':
                change = load_json(scoped_reference(c, scoped_path_ref(c, args.request)))
                require(set(change) == {'previous', 'current'}, 'continuation_dependency_request')
                result = dependency_impact(c, change['previous'], change['current'])
            else:
                packet = scoped_path_ref(c, args.packet)
                if args.operation == 'resume':
                    cursor = json.loads(args.cursor_json) if args.cursor_json else None
                    result = continuation_window(c, packet, args.section, cursor=cursor)
                else:
                    result = continuation_source(c, packet, args.section, args.position, offset=args.offset)
        print(json.dumps(result,ensure_ascii=False,separators=(',', ':'),allow_nan=False))
        return 78 if result.get('status') == 'blocked' else 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({'status':'blocked','code':getattr(exc,'code',str(exc))})); return 78


if __name__ == '__main__':
    raise SystemExit(main())
