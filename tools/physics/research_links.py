#!/usr/bin/env python3
"""Prepare source-linked inputs and read existing Task gates; never mutate owners."""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
import re
import sys

from source_records import ROOT, local_path, freshness, safe_relative, sha
from validate_research import (RecordError, document_locator, reference, require,
                               source_locator, validate_problem)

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
    manifest = json.loads(scoped_reference(c, manifest_ref).read_text())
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
    validate_problem(request['question'], manifest['root'], c.a['fit']['reads'], manifest['documents'])
    source_locator(request['original'], c.a['fit']['reads'])
    for loc in [request['interpreted']] + request['assumptions']:
        document_locator(loc, doc, c.a['fit']['reads'])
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
    c.current()
    return {'schema_version':1,'intake':intake,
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
            'canonical_writer':c.o['writer'],'owner_mutated':False}


def retained_assembly(c, manifest_path, document_id, result_id):
    require(result_id in c.o['results'], 'research_result_missing')
    result = c.o['results'][result_id]
    c.call('result_current', result, c.task, c.root, c.folder)
    sid = c.o['assignments'][result['assignment_id']]['subtask_id']
    verified = c.call('verified_current', sid, c.task, c.root, c.folder)
    require(verified['result_id'] == result_id, 'research_result_not_current_verified')
    manifest = json.loads(scoped_reference(c,scoped_path_ref(c,manifest_path)).read_text())
    doc = next((d for d in manifest['documents'] if d['document_id'] == document_id), None)
    require(doc is not None, 'research_assembly_document')
    delivery = doc['delivery']; record = json.loads(scoped_reference(c,delivery['record']).read_text())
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
            'build_record':delivery['record'],'build_observation':'current',
            'materialization':'none; canonical source and shared fragment are referenced without copies',
            'scientific_limit':'Existing argument/review statuses remain authoritative; build/Task approval supplies no proof certificate.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=('intake','chain','assembly'))
    parser.add_argument('--binding-json'); parser.add_argument('--policy-json')
    parser.add_argument('--request'); parser.add_argument('--manifest')
    parser.add_argument('--document'); parser.add_argument('--result'); parser.add_argument('--subtask')
    args = parser.parse_args()
    try:
        c = context(json.loads(args.binding_json),json.loads(args.policy_json)) if args.binding_json else None
        if args.operation == 'intake':
            if c:
                require(c.scope(str(safe_relative(args.request))), 'research_input_read_scope')
            request = json.loads(local_path(ROOT/safe_relative(args.request),regular=True).read_text())
            result = prepare_packet(c,request,args.manifest) if c else normalize_intake(request)
        else:
            require(c is not None,'research_current_owner_context_required')
            result = workflow_chain(c,args.subtask) if args.operation == 'chain' else retained_assembly(
                c,args.manifest,args.document,args.result)
        print(json.dumps(result,ensure_ascii=False)); return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({'status':'blocked','code':getattr(exc,'code',str(exc))})); return 78


if __name__ == '__main__':
    raise SystemExit(main())
