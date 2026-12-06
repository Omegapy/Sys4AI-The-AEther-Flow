"""Advance one recorded article review through the existing local owners."""
from __future__ import annotations

from contextlib import nullcontext
from pathlib import Path
import sys

from project_commit_article import article_for_source, verify_article_row
from project_commit_flow import review_row
from project_commit_git import (Hold, ScopedCheckpoint, atomic_bytes, decode_json, digest, encode, file_bytes,
                                load_json, require, safe_file)
from project_commit_research import route
from project_commit_owners import (CONTROL, apply_ontology, article_ontology_owner, canonical, capture,
                                   changes_from_rows, complete, complete_source, current, generated, graph_records,
                                   memory_reuse, owner, owner_timeout, product_manifest, raw, wiki_links, wiki_page)


ONTOLOGY_SCRIPTS = Path(__file__).resolve().parents[2] / 'ontology/scripts'
if str(ONTOLOGY_SCRIPTS) not in sys.path:
    sys.path.append(str(ONTOLOGY_SCRIPTS))

from ontology_article_config import CONFIG, GRAPH_ROOT, admit, authorize, read_sources
from ontology_build import WIKI_INTENT
from ontology_core import OntologyError, atomic_write, load_project


POLICY = 'control_records/project-commit/article-publication-policy.json'
ADOPTION = 'control_records/project-commit/article-publication-adoption.json'
POLICY_FIELDS = {'schema_version', 'enabled', 'project_id', 'project_root', 'acceptance_routes',
                 'source_prefix', 'graph_root', 'operations'}
APPROVAL_FIELDS = {'schema_version', 'operation', 'project_id', 'project_root', 'policy_sha256', 'authority_note'}
PREVIOUS = {'previous_policy_sha256', 'previous_adoption_sha256'}
ROUTES = {'native-v2', 'native-v3', 'standalone-v1'}
OPERATIONS = ['admit-sources', 'publish-ontology', 'build-wiki']
ARTICLE_SUBJECT = 'article'
ADMIT = ARTICLE_SUBJECT + '/admission'
PUBLISH = ARTICLE_SUBJECT + '/ontology'
WIKI = 'products/build-wiki'


def shape(value, fields, code):
    require(isinstance(value, dict) and set(value) == fields and type(value['schema_version']) is int
            and value['schema_version'] == 1, code, 'Use the exact supported article publication envelope.')


def load_selected(cp, path):
    if isinstance(cp, ScopedCheckpoint):
        value = decode_json(cp.input_bytes(path))
        require(isinstance(value, dict), "invalid_json", "Expected an exact project owner input object.")
        return value
    return load_json(safe_file(cp.repo.root, path))


def local_policy(cp, value):
    shape(value, POLICY_FIELDS, 'article_policy')
    require(value['project_id'] == cp.project and value['project_root'] == str(cp.repo.root),
            'article_policy_root', 'The selected article policy belongs to another project or checkout.')
    require(type(value['enabled']) is bool and value['source_prefix'] == 'Research/Problems/'
            and value['graph_root'] == GRAPH_ROOT and value['operations'] == OPERATIONS
            and isinstance(value['acceptance_routes'], list) and value['acceptance_routes']
            and all(isinstance(route, str) for route in value['acceptance_routes'])
            and set(value['acceptance_routes']) <= ROUTES
            and len(value['acceptance_routes']) == len(set(value['acceptance_routes'])),
            'article_policy_scope', 'Select only supported local article routes, exact sources and owner operations.')
    require(value['enabled'], 'article_policy_disabled', 'The article publication policy is disabled.')
    return value


def approval(cp, selected, expected, policy_hash):
    data = cp.input_bytes(selected) if isinstance(cp, ScopedCheckpoint) else raw(cp.repo, selected)
    value = decode_json(data)
    previous = set(value) & PREVIOUS if isinstance(value, dict) else set()
    shape(value, APPROVAL_FIELDS | (PREVIOUS if previous else set()), 'article_policy_approval')
    require(digest(data) == expected and value['operation'] == 'adopt-article-publication'
            and value['project_id'] == cp.project and value['project_root'] == str(cp.repo.root)
            and value['policy_sha256'] == policy_hash and isinstance(value['authority_note'], str)
            and 0 < len(value['authority_note'].strip()) <= 2000,
            'article_policy_approval', 'This project needs exact separate authority to adopt these policy bytes.')
    if not previous:
        return None
    from project_commit_flow import hash_value
    return {POLICY: hash_value(value['previous_policy_sha256'], 'previous_policy_sha256'),
            ADOPTION: hash_value(value['previous_adoption_sha256'], 'previous_adoption_sha256')}


def adopt(cp, args, *, admission=nullcontext):
    repo = cp.repo
    policy = cp.input_bytes(args.policy) if isinstance(cp, ScopedCheckpoint) else raw(repo, args.policy)
    local_policy(cp, decode_json(policy))
    policy_hash = digest(policy)
    previous = approval(cp, args.approval, args.approval_sha256, policy_hash)
    authority = load_selected(cp, args.authority)
    config = load_selected(cp, CONFIG)
    require(authority.get('actor_kind') == 'director', 'article_policy_owner',
            'The bound Project Director owns adoption of the separately approved policy.')
    authorize(repo.root, config, cp.project, authority, [POLICY, ADOPTION])
    receipt = {'schema_version': 1, 'kind': 'article-publication-policy-adoption',
               'project_id': cp.project, 'project_root': str(repo.root), 'policy_sha256': policy_hash,
               'project_sha256': current(repo, 'project.json'), 'director_binding': config['publication']['binding'],
               'approval': {'path': args.approval, 'sha256': args.approval_sha256},
               'actor_id': authority['actor_id']}
    old_policy = raw(repo, POLICY, optional=True)
    old_receipt = raw(repo, ADOPTION, optional=True)
    with admission():
        if isinstance(cp, ScopedCheckpoint):
            cp.guard_owner("ontology", [POLICY, ADOPTION], authority=authority)
            authorize(repo.root, load_selected(cp, CONFIG), cp.project, authority, [POLICY, ADOPTION])
        if cp.goal_intent is not None:
            receipt['goal_intent'] = cp.goal_intent
        receipt_bytes = canonical(receipt)
        if cp.goal_intent is None and old_policy == policy and old_receipt is not None:
            retained = decode_json(old_receipt)
            if isinstance(retained, dict) and 'goal_intent' in retained and {
                    key: value for key, value in retained.items() if key != 'goal_intent'} == receipt:
                receipt_bytes = old_receipt
        if previous:
            adopt_successor(cp, previous, {POLICY: policy, ADOPTION: receipt_bytes})
        elif cp.goal_intent is not None:
            adopt_first_goal_policy(cp, policy, receipt_bytes, old_policy, old_receipt)
        else:
            require(str(repo.root) not in cp.state.get('article_policy_intents', {})
                    and old_policy in (None, policy) and old_receipt in (None, receipt_bytes)
                    and (old_policy is None or old_receipt is not None), 'article_policy_conflict',
                    'Existing unowned or changed policy bytes require their exact adoption owner.')
            if old_receipt is None:
                atomic_write(repo.root, ADOPTION, receipt_bytes, None)
            if old_policy is None:
                atomic_write(repo.root, POLICY, policy, None)
        adopted(cp)
    return {'status': 'adopted', 'policy': {'path': POLICY, 'sha256': policy_hash},
            'receipt': {'path': ADOPTION, 'sha256': digest(receipt_bytes)}}


def adopt_first_goal_policy(cp, policy, receipt, old_policy, old_receipt):
    repo = cp.repo
    key = str(repo.root)
    intents = cp.state.setdefault('article_policy_intents', {})
    expected = {'kind': 'first-adoption', 'goal_intent': cp.goal_intent,
                'after': {POLICY: digest(policy), ADOPTION: digest(receipt)}}
    recorded = intents.get(key)
    require(recorded is None or recorded == expected, 'goal_recovery_required',
            'Resume the exact adopted-policy operation under its original goal intent.')
    require(old_policy in (None, policy) and old_receipt in (None, receipt)
            and (old_policy is None or old_receipt is not None), 'article_policy_conflict',
            'Existing unowned or changed policy bytes require their exact adoption owner.')
    if recorded is None and old_policy == policy and old_receipt == receipt:
        return
    if recorded is None:
        intents[key] = expected
        cp.save()
    if old_receipt is None:
        atomic_write(repo.root, ADOPTION, receipt, None)
    if old_policy is None:
        atomic_write(repo.root, POLICY, policy, None)
    adopted(cp, verify_successor=True)
    del intents[key]
    cp.save()


def adopt_successor(cp, previous, selected):
    root = str(cp.repo.root)
    intents = cp.state.setdefault('article_policy_intents', {})
    observed = {path: current(cp.repo, path) for path in selected}
    after = {path: digest(data) for path, data in selected.items()}
    renew_binding = previous[POLICY] == after[POLICY] and previous[ADOPTION] != after[ADOPTION]
    if renew_binding:
        require(cp.goal_intent is None, 'article_policy_conflict',
                'Renew the standing policy binding through the ordinary Director adoption route.')
    retained_path = f"article-adoption-history/{previous[ADOPTION]}.json"
    expected = {'before': previous, 'after': after}
    if cp.goal_intent is not None:
        expected['goal_intent'] = cp.goal_intent
    intent = intents.get(root)
    if intent is None:
        if observed == after:
            if renew_binding:
                verify_retained_adoption(cp, retained_path, previous[ADOPTION])
            return
        require(observed == previous, 'article_policy_conflict',
                'The reviewed predecessor policy and adoption must match the current installed pair.')
        if renew_binding:
            prior, prior_bytes = read_adoption_receipt(cp, previous[POLICY])
            desired_binding = decode_json(selected[ADOPTION])['director_binding']
            require('goal_intent' not in prior and digest(prior_bytes) == previous[ADOPTION]
                    and desired_binding == load_selected(cp, CONFIG)['publication']['binding'],
                    'article_policy_conflict', 'The reviewed adoption or current Director binding changed.')
            require_same_director_scope(prior['director_binding'], desired_binding)
            checkpoint_owner_input(cp, retained_path, prior_bytes)
        else:
            adopted(cp)
            require(not current(cp.repo, WIKI_INTENT) and not any(
                        review['packet']['worktree'] == cp.worktree_key
                        and review.get('article_publication', {}).get('state') == 'due'
                        and (review['article_publication'].get('intent') or {}).get('identity', {}).get('policy_sha256')
                        == previous[POLICY] for review in cp.state['reviews'].values()),
                    'article_policy_publication_pending', 'Finish the owner work bound to the predecessor policy before adoption.')
        intents[root] = expected
        cp.save()
    else:
        require(intent == expected and observed in (previous, after, {**previous, ADOPTION: after[ADOPTION]}),
                'article_policy_conflict', 'Resume the exact adoption intent and preserve any changed owner bytes.')
    if renew_binding:
        verify_retained_adoption(cp, retained_path, previous[ADOPTION])
    for path in (ADOPTION, POLICY):
        if observed[path] != after[path]:
            atomic_write(cp.repo.root, path, selected[path], previous[path])
    adopted(cp, verify_successor=True)
    del intents[root]
    cp.save()


def require_same_director_scope(prior, selected):
    fields = {'actor_id', 'authority', 'scope'}
    require(set(prior) == set(selected) == fields
            and prior != selected
            and prior['actor_id'] == selected['actor_id'] and prior['scope'] == selected['scope']
            and [ref['path'] for ref in prior['authority']] == [ref['path'] for ref in selected['authority']],
            'article_policy_conflict', 'Renew only changed governing hashes for the same Director and scope.')


def verify_retained_adoption(cp, path, expected_sha256):
    data = file_bytes(safe_file(cp.directory, path), optional=True, limit=4_000_000)
    require(data is not None and digest(data) == expected_sha256, 'article_policy_conflict',
            'The exact predecessor adoption receipt is unavailable in owner history.')


def read_adoption_receipt(cp, policy_hash):
    repo = cp.repo
    receipt_bytes = raw(repo, ADOPTION, optional=True)
    require(receipt_bytes is not None, 'article_policy_unadopted', 'The standing policy has no exact adoption receipt.')
    receipt = decode_json(receipt_bytes)
    require(receipt['schema_version'] == 1 and receipt['kind'] == 'article-publication-policy-adoption'
            and receipt['project_id'] == cp.project and receipt['project_root'] == str(repo.root)
            and receipt['policy_sha256'] == policy_hash and receipt['project_sha256'] == current(repo, 'project.json')
            and receipt['actor_id'] == receipt['director_binding']['actor_id'], 'article_policy_unadopted',
            'The adoption receipt no longer matches this exact project or policy.')
    approval(cp, receipt['approval']['path'], receipt['approval']['sha256'], policy_hash)
    return receipt, receipt_bytes


def adopted(cp, *, verify_successor=False):
    repo = cp.repo
    require(verify_successor or str(repo.root) not in cp.state.get('article_policy_intents', {}),
            'article_policy_adoption_pending', 'Resume the exact Project Director adoption to verify the standing policy.')
    policy_bytes = raw(repo, POLICY, optional=True)
    require(policy_bytes is not None, 'article_policy_missing', 'The standing article policy is awaiting exact owner adoption.')
    policy = local_policy(cp, decode_json(policy_bytes))
    config = load_selected(cp, CONFIG)
    policy_hash = digest(policy_bytes)
    receipt, _ = read_adoption_receipt(cp, policy_hash)
    require(receipt['director_binding'] == config['publication']['binding'], 'article_policy_unadopted',
            'The adoption receipt no longer matches the current Director binding.')
    return policy, policy_hash, config


def initial_state(review):
    findings = review['decision']['findings']
    selected = any(item['decision'] == 'publish' for item in findings)
    blocked = any(item['decision'] == 'blocked' for item in findings)
    return {'review_sha256': review['decision_sha256'], 'state': 'due' if selected else 'blocked' if blocked else 'none',
            'intent': None, 'local': None, 'git': {'state': 'not_selected'}, 'memory': {}}


def state_for(cp, review):
    publication = review.get('article_publication')
    if publication is None:
        publication = review['article_publication'] = initial_state(review)
        cp.save()
    require(publication['review_sha256'] == review['decision_sha256'], 'article_review_changed',
            'Publication state belongs to another review. Preserve its original actions.')
    return publication


def next_step(review):
    actions = review['actions']
    for step in (ADMIT, PUBLISH, WIKI):
        if actions.get(step, {}).get('status') != 'complete':
            return step
    return WIKI  # Durable outputs may be ready while the final reader readback is still due.


def result_for(review, *, pending=None):
    state = review['article_publication']
    findings = [{key: value[key] for key in ('id', 'decision', 'reason')}
                for value in review['decision']['findings']]
    blocked = [finding for finding in findings if finding['decision'] == 'blocked']
    if blocked and not pending:
        pending = {'code': 'research_findings_pending', 'findings': blocked}
    response = {'status': 'pending' if pending or state['state'] in {'due', 'blocked'} else 'complete',
                'source': review['packet']['source'],
                'review_sha256': state['review_sha256'], 'publication': state['state'], 'local': state['local'],
                'memory': state['memory'], 'git': state['git'], 'findings': findings}
    if 'review_id' in review['packet']:
        response['review_id'] = review['packet']['review_id']
    if state['state'] == 'due':
        response['next_step'] = next_step(review)
    if pending:
        response['pending'] = pending
        response['code'] = pending['code']
    return response


def verified_memory(cp, review, accepted, request_path):
    state = review['article_publication']
    matches = {(ref['path'], ref['sha256']) for ref in accepted['primary_sources']}
    request = load_selected(cp, request_path) if request_path else None
    selected = {item['id'] for item in review['decision']['subjects']
                if item['memory']['decision'] in {'publish', 'supersede'}}
    if request:
        require(request.get('kind') == 'memory' and request.get('subject') in selected,
                'article_memory_scope', 'Select an independently authorized reviewed memory action for this article.')
    for subject in review['decision']['subjects']:
        identity, decision = subject['id'], subject['memory']
        try:
            if decision['decision'] == 'reuse':
                note = owner(cp.repo, 'memory', 'read', decision['note'])
                note_refs = {(ref['path'], ref['sha256']) for ref in note['metadata']['sources']}
                reviewed_refs = {(ref['path'], ref['sha256']) for ref in subject['evidence'] if ref['revision'] == review['packet']['source']}
                require(note_refs & matches & reviewed_refs, 'article_memory_evidence',
                        'The selected note must match the exact committed primary evidence of this article.')
                saved = memory_reuse(cp, review, subject)['result']
            elif decision['decision'] in {'publish', 'supersede'}:
                input_request = request if request and request['subject'] == identity else None
                saved = capture(cp, review, subject, input_request)['result']
            else:
                saved = {'disposition': decision['decision'], 'reason': decision['reason']}
        except Hold as error:
            saved = {'disposition': 'pending', **error.result}
        if state['memory'].get(identity) != saved:
            state['memory'][identity] = saved
            cp.save()


def collect_findings(review):
    findings = [value for value in review['decision']['findings'] if value['decision'] == 'publish']
    refs = list({encode(ref): ref for value in findings for ref in value['sources']}.values())
    sources = [{'path': ref['path'], 'sha256': ref['sha256'], 'locator': ref['locator'].replace(' ', ':', 1)} for ref in refs]
    records = {record['@id']: record for value in findings for record in value['records']}
    prior = {entry['id']: entry['sha256'] for value in findings for entry in value['prior']}
    return refs, sources, records, prior


def prepare_intent(cp, review, accepted, policy_hash, records, prior):
    repo = cp.repo
    project = load_project(repo.root, expected_project_id=cp.project)
    article_id = accepted['article_id']
    default = f'{GRAPH_ROOT}/{article_id}.jsonld'
    new_graph = default if any(identifier not in project.by_id for identifier in records) else None
    targets = {}
    correction_sources = []
    for identifier, candidate in records.items():
        existing = project.by_id.get(identifier)
        require(prior.get(identifier) == (digest(encode(existing)) if existing else None),
                'article_prior_changed', 'Compare the exact current canonical record before publishing.', ontology_id=identifier)
        path = default
        if existing:
            path = project.locations[identifier].partition('#')[0]
            require(path in project.config['project_files'] and path.startswith('ONTOLOGY/modules/project/')
                    and any(ref['path'].startswith(accepted['scope']) for ref in existing.get('sources', [])),
                    'article_graph_scope', 'A correction needs the existing article-owned project graph.', ontology_id=identifier)
            correction_sources.extend(existing.get('sources', []))
        require(existing != candidate, 'article_unchanged_record', 'An unchanged answer already has a canonical record.', ontology_id=identifier)
        targets.setdefault(path, {})[identifier] = candidate

    changes = []
    for path, updates in sorted(targets.items()):
        if path in project.config['project_files']:
            before = raw(repo, path)
        else:
            require(path == new_graph and current(repo, path) is None, 'article_graph_unowned',
                    'A new article must start with an owner-selected empty graph.', path=path)
            before = canonical({'@context': project.config['context']['path'], '@graph': []})
        graph, known = graph_records(before)
        known.update(updates)
        graph['@graph'] = list(known.values())
        after = canonical(graph)
        require(len(after) <= 250000, 'article_graph_capacity', 'The selected graph exceeds the installed ontology owner’s file limit.', path=path)
        changes.append({'path': path, 'expected_sha256': digest(before), 'content': after.decode(), 'sha256': digest(after)})
    identity = {'project_id': cp.project, 'article_id': article_id, 'version': accepted['version'],
                'source': review['packet']['source'], 'packet_sha256': review['packet_sha256'],
                'review_sha256': review['decision_sha256'], 'policy_sha256': policy_hash}
    key = digest(encode(identity))[:48]
    proposal = {'schema_version': 1, 'operation': 'publish', 'operation_id': f'ONTOP-article-{key}',
                'reason': 'Publish exact article findings reviewed for source ' + identity['source'] + '.',
                'changes': changes}
    return {'identity': {**identity, 'operation_id': f'ONTART-{key}'}, 'graph': new_graph, 'proposal': proposal,
            **({'correction_sources': correction_sources} if correction_sources else {})}


def admission_step(cp, review, context, sources, authority):
    repo = cp.repo
    bound = {'identity': context['identity'], 'sources': sources, 'graph': context['graph']}
    config = load_selected(cp, CONFIG)
    if (context.get('correction_sources') and context['graph'] is None
            and all(ref['path'] in config['source_allowlist'] for ref in sources)):
        authorize(repo.root, config, cp.project, authority, [CONFIG])
        read_sources(repo.root, context['identity']['article_id'], sources)
        health = owner(repo, 'ontology', 'health', '--scope', 'canonical', accepts_degraded=True)
        original = {encode(ref) for ref in context.get('correction_sources', [])}
        stale = {encode({key: item[key] for key in ('path', 'sha256', 'locator')})
                 for item in health['sources'] if item['status'] != 'current'}
        require(health['validation']['valid'] is True and stale <= original, 'article_admission_not_ready',
                'Reconcile canonical readiness for sources outside the exact reviewed correction.')
        proposal = context['proposal']
        preview = article_ontology_owner(repo, 'preview', proposal=proposal)
        require(preview['valid'] is True and preview['payload_sha256'] == digest(canonical(proposal)),
                'article_admission_not_ready', 'The complete corrected graph must cite current sources.')
        complete(cp, review, ADMIT, bound, {'disposition': 'reused', 'config_sha256': current(repo, CONFIG)}, local=True)
        return
    if isinstance(cp, ScopedCheckpoint):
        cp.rejoin()
        cp.phase("effect_pending")
    received, path = admit(repo.root, context['identity'], sources, context['graph'], authority,
                           check_budget=lambda: owner_timeout(180))
    health = owner(repo, 'ontology', 'health', '--scope', 'canonical', accepts_degraded=True)
    require(health.get('canonical_ready') is True, 'article_admission_not_ready',
            'Reopen canonical readiness after the configuration owner’s exact admission.')
    changes = changes_from_rows(received['changes'])
    anchor = {'path': path, 'sha256': current(repo, path), 'actor': received['owner']['actor_id'],
              'kind': received['owner']['actor_kind'], 'operation_id': received['identity']['operation_id'],
              'evidence_sha256': received['owner']['authority_sha256']}
    complete(cp, review, ADMIT, bound, {'receipt': anchor}, changes, local=True)


def checkpoint_owner_input(cp, name, data):
    directory = cp.workspace() if isinstance(cp, ScopedCheckpoint) else cp.directory
    path = safe_file(directory, name)
    if path.exists():
        require(file_bytes(path, limit=4_000_000) == data, 'article_owner_input_changed', 'The exact private owner input has changed.')
    else:
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        atomic_bytes(path, data, mode=0o600)


def publish_step(cp, review, context, refs, records, authority, config):
    repo = cp.repo
    proposal = context['proposal']
    operation = proposal['operation_id']
    paths = [item['path'] for item in proposal['changes']]
    authorize(repo.root, config, cp.project, authority, paths)
    subject = {'id': ARTICLE_SUBJECT, 'ontology': {'decision': 'publish', 'sources': refs,
                                                   'affected_ids': list(records)}}
    checkpoint_owner_input(cp, f'article-owner/{operation}/proposal.json', canonical(proposal))
    intent_bytes = raw(repo, f'{CONTROL}/intents/{operation}.json', optional=True)
    preview = (decode_json(intent_bytes)['preview'] if intent_bytes
               else article_ontology_owner(repo, 'preview', proposal=proposal))
    expected = preview['preview_sha256']
    if raw(repo, f'{CONTROL}/receipts/{operation}.json', optional=True):
        request = {'kind': 'ontology-receipt', 'operation_id': operation, 'preview_sha256': expected}
    else:
        require(preview['valid'] is True and preview['payload_sha256'] == digest(canonical(proposal)),
                'article_ontology_preview', 'The installed owner did not validate this exact reviewed proposal.')
        grant = {**{key: value for key, value in authority.items() if key != 'project_root'},
                 'grant_id': 'ONTGRANT-article-' + digest(canonical([operation, authority]))[:48], 'operation': 'publish',
                 'payload_sha256': preview['payload_sha256'], 'preview_sha256': expected,
                 'config_sha256': current(repo, CONFIG), 'scope': paths,
                 'reviewed_records': [{key: item[key] for key in ('path', 'sha256', 'expected_sha256')}
                                      for item in proposal['changes']]}
        grant_bytes = canonical(grant)
        checkpoint_owner_input(cp, f'article-owner/{operation}/{digest(grant_bytes)}.grant.json', grant_bytes)
        request = {'kind': 'ontology', 'operation_id': operation, 'preview_sha256': expected,
                   'proposal': proposal, 'grant': grant}
    if isinstance(cp, ScopedCheckpoint):
        cp.rejoin()
        cp.phase("effect_pending")
    apply_ontology(cp, review, subject, request, local=True)


def verify_publication(cp, review, records):
    repo = cp.repo
    published = review['actions'][PUBLISH]['result']
    require(current(repo, published['receipt']) == published['receipt_sha256'], 'article_ontology_receipt_changed',
            'The canonical publication receipt no longer matches its verified version.')
    project = load_project(repo.root, expected_project_id=cp.project)
    for identifier, record in records.items():
        require(project.by_id.get(identifier) == record, 'article_ontology_readback',
                'The canonical entry or typed relationship differs from the reviewed record.', ontology_id=identifier)
    return published


def wiki_step(cp, review, records, authority, config):
    repo = cp.repo
    authorize(repo.root, config, cp.project, authority,
              ['ONTOLOGY/WIKI/', '.sys4ai/ontology/manifests/build-wiki.json', WIKI_INTENT])
    published = verify_publication(cp, review, records)
    health = owner(repo, 'ontology', 'health', '--scope', 'selected', accepts_degraded=True)
    require(health.get('canonical_ready') is True, 'ontology_not_ready', 'The current ontology sources require owner reconciliation.')
    if isinstance(cp, ScopedCheckpoint):
        cp.rejoin()
        cp.phase("effect_pending")
    generated(cp, review, 'build-wiki', health, local=True)
    pages, manifest = wiki_readback(cp, review, records)
    state = review['article_publication']
    state['local'] = {'state': 'verified', 'operation_id': published['operation_id'],
                      'canonical_receipt': {'path': published['receipt'], 'sha256': published['receipt_sha256']},
                      'wiki_manifest': manifest, 'pages': pages}
    state['state'] = 'published'
    if not any(finding['decision'] == 'blocked' for finding in review['decision']['findings']):
        review['completion'] = {'source': review['packet']['source'], 'review_sha256': review['decision_sha256'],
                                'followup': None}
    cp.save()


def wiki_readback(cp, review, records):
    repo = cp.repo
    health = owner(repo, 'ontology', 'health', '--scope', 'selected', accepts_degraded=True)
    wiki_links(repo)
    path, sha, manifest = product_manifest(repo, 'build-wiki')
    require(health['generated']['build-wiki']['status'] == 'current'
            and manifest['context']['snapshot_sha256'] == health['context']['snapshot_sha256'],
            'article_wiki_manifest', 'The installed wiki manifest does not match the current canonical snapshot.')
    pages = []
    for identifier in sorted(records):
        page, data = wiki_page(repo, identifier)
        page_sha = digest(data.encode())
        require(manifest['outputs'].get(page) == page_sha, 'article_wiki_manifest',
                'The exact rendered page is missing from the live wiki manifest.', path=page)
        pages.append({'id': identifier, 'path': page, 'sha256': page_sha})
    verify_publication(cp, review, records)
    return pages, {'path': path, 'sha256': sha}


def other_build_pending(cp, review, step):
    if not current(cp.repo, WIKI_INTENT):
        return False
    return step != WIKI or review['actions'].get(WIKI, {}).get('status') != 'started'


def advance(cp, source, authority_path, *, one_step=False, memory_request=None):
    review = review_row(cp, source)
    require(review.get('decision'), 'article_review_pending', 'Complete the exact native review before article advancement.')
    state = state_for(cp, review)
    try:
        # Intake ran the native owner validator before persisting this exact
        # accepted version. Reopen the unchanged canonical Task and owner bytes.
        accepted = verify_article_row(cp, review, reopen_delivery=False)['accepted']
        if not one_step:
            verified_memory(cp, review, accepted, memory_request)
        if state['state'] == 'published':
            # Reopen current reader output without rewriting the original receipt.
            _, _, records, _ = collect_findings(review)
            pages, manifest = wiki_readback(cp, review, records)
            return {**result_for(review), 'current_wiki': {'pages': pages, 'manifest': manifest}}
        if state['state'] != 'due':
            return result_for(review)
        require(authority_path, 'article_owner_required', 'Select the actual current native publication owner.')
        authority = load_selected(cp, authority_path)
        policy, policy_hash, config = adopted(cp)
        require(route(accepted) in policy['acceptance_routes']
                and accepted['scope'] == policy['source_prefix'] + accepted['article_id'] + '/',
                'article_policy_route', 'The accepted work requires adoption of its publication route and scope.')
        refs, sources, records, prior = collect_findings(review)
        read_sources(cp.repo.root, accepted['article_id'], sources)
        step = next_step(review)
        if isinstance(cp, ScopedCheckpoint):
            cp.guard_owner("ontology", authority=authority)
        require(not other_build_pending(cp, review, step), 'article_wiki_recovery_pending',
                'Resume the exact interrupted wiki owner operation before advancing another article.')
        if not state['intent']:
            authorize(cp.repo.root, config, cp.project, authority, [CONFIG])
            state['intent'] = prepare_intent(cp, review, accepted, policy_hash, records, prior)
            cp.save()
        context = state['intent']
        require(context['identity']['policy_sha256'] == policy_hash, 'article_policy_changed',
                'The original operation belongs to another standing policy version.')
        while state['state'] == 'due':
            if step == ADMIT:
                admission_step(cp, review, context, sources, authority)
            elif step == PUBLISH:
                publish_step(cp, review, context, refs, records, authority, load_selected(cp, CONFIG))
            else:
                wiki_step(cp, review, records, authority, load_selected(cp, CONFIG))
            if one_step:
                break
            step = next_step(review)
        if one_step and state['state'] == 'published':
            verified_memory(cp, review, accepted, None)
        return result_for(review)
    except OntologyError as error:
        return result_for(review, pending=error.as_dict())
    except Hold as error:
        return result_for(review, pending=error.result)


def reopen_session_step(cp, review, step):
    """Read the exact completed original step without advancing its successor."""
    verify_article_row(cp, review, reopen_delivery=False)
    action = review["actions"].get(step)
    require(action and action["status"] == "complete", "session_effect_reconciliation",
            "The original selected article step has no complete owner receipt.")
    if step == ADMIT:
        receipt = action["result"].get("receipt")
        if receipt is not None:
            require(current(cp.repo, receipt["path"]) == receipt["sha256"], "article_admission_changed",
                    "The exact selected configuration owner receipt changed.")
        else:
            require(action["result"].get("disposition") == "reused"
                    and current(cp.repo, CONFIG) == action["result"]["config_sha256"], "article_admission_changed",
                    "The prior selected configuration reuse no longer matches.")
        _, _, config = adopted(cp)
        require(config["project"]["id"] == cp.project, "article_authority_root",
                "The selected configuration no longer applies to this project.")
    else:
        _, _, records, _ = collect_findings(review)
        if step == PUBLISH:
            verify_publication(cp, review, records)
        elif step == WIKI:
            wiki_readback(cp, review, records)
        else:
            raise Hold("session_effect_reconciliation", "The original selected article step is unsupported.")
    return result_for(review)


def due_source(cp):
    branch = cp.repo.head()[0]
    for source in cp.state.get('article_review_order', []):
        row = cp.state['reviews'][source]
        if row.get('article_publication', {}).get('state') != 'due':
            continue
        article = article_for_source(cp, source)
        if article and article['worktree'] == cp.worktree_key and article['branch'] == branch:
            return source
    return None


def followup_actions(review):
    actions = {}
    for key in (ADMIT, PUBLISH):
        action = review['actions'][key]
        changes = {p: pair for p, pair in action['changes'].items() if not p.startswith('.sys4ai/')}
        actions[key] = {**action, 'changes': changes}
    return actions


def followup(cp, args, *, admission=nullcontext):
    """Commit only the selected canonical article deltas after local verification."""
    from project_commit_proof import receipt_path, verify_followup

    repo = cp.repo
    review = review_row(cp, args.source)
    source, review_id = review['packet']['source'], review['packet'].get('review_id')
    require(article_for_source(cp, args.source) is not None and review.get('article_publication', {}).get('state') == 'published',
            'article_local_pending', 'An article follow-up requires a prior verified local result.')
    require(review['completion'], 'research_findings_pending', 'Resolve all findings before Git delivery of this review.')
    require(repo.ancestor(source, repo.head()[1]), 'article_git_source_unreachable',
            'Git follow-up delivery requires the accepted source in the checked-out branch history.')
    state = review['article_publication']
    data = raw(repo, args.approval)
    approval_value = decode_json(data)
    fields = {'schema_version', 'operation', 'project_id', 'project_root', 'source', 'review_sha256', 'authority_note'}
    shape(approval_value, fields, 'article_git_approval')
    require(digest(data) == args.approval_sha256 and approval_value['operation'] == 'commit-article-followup'
            and approval_value['project_id'] == cp.project and approval_value['project_root'] == str(repo.root)
            and approval_value['source'] == source and approval_value['review_sha256'] == state['review_sha256']
            and isinstance(approval_value['authority_note'], str) and 0 < len(approval_value['authority_note'].strip()) <= 2000,
            'article_git_approval', 'Select the separate exact local Git authority for this reviewed article.')
    authority = load_selected(cp, args.authority)
    config = load_selected(cp, CONFIG)
    actions = followup_actions(review)
    authorize(repo.root, config, cp.project, authority,
              sorted({receipt_path(source, review_id), *(p for value in actions.values() for p in value['changes'])}))
    bound = {'path': args.approval, 'sha256': args.approval_sha256}
    require(state['git'].get('approval', bound) == bound, 'article_git_approval_changed',
            'Retry the original separately approved Git operation.')
    if before := state['git'].get('commit'):
        require(verify_followup(repo, cp.project, before) and repo.ancestor(before, repo.head()[1]),
                'article_git_unreachable', 'The recorded article follow-up is unavailable on this branch.')
        return result_for(review)
    with admission():
        return commit_article_followup(cp, review, actions, source, review_id, bound)


def commit_article_followup(cp, review, actions, source, review_id, bound):
    state = review['article_publication']
    txn = cp.state['git_transaction'] or {}
    require('goal_intent' not in txn or txn['goal_intent'] == cp.goal_intent,
            'goal_recovery_required', 'Reconcile this Git transaction under its exact original goal intent.')
    state['git'] = {'state': 'pending', 'approval': bound}
    cp.save()
    try:
        if txn := cp.state['git_transaction']:
            require(txn['kind'] == 'followup' and txn['source'] == source and txn.get('review_id') == review_id,
                    'git_transaction_pending',
                    'Reconcile the unrelated Git operation; the verified local article remains available.')
            cp.finish_commit(cp.resume_commit())
        completion = complete_source(cp, {**review, 'actions': actions}, source)
        state['git'] = {'state': 'committed', 'commit': completion['followup'], 'approval': bound}
        cp.save()
        return result_for(review)
    except Hold as error:
        state['git'] = {'state': 'held', 'approval': bound, 'code': error.result['code']}
        cp.save()
        return result_for(review, pending=error.result)
