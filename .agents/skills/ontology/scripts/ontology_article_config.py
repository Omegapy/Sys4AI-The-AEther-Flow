"""Own the exact append-only configuration change for an accepted article."""
from __future__ import annotations

import re

from ontology_authority import (active_managers, validate_director_binding, validate_manager_binding,
                                validate_native_observation, within)
from ontology_core import (_load_project, allowed_source_path, atomic_write, canonical_bytes, check_locator,
                           decode_json, exact, load_project, operation_lock, read_bytes,
                           require, safe_path, sha256)


CONFIG = 'ontology.yaml'
GRAPH_ROOT = 'ONTOLOGY/modules/project/articles'
LOCK = 'control_records/ontology/publication.lock'
RECEIPTS = 'control_records/project-commit/article-admissions'
AUTHORITY_FIELDS = ('schema_version', 'project_id', 'project_root', 'actor_id', 'actor_kind',
                    'native_receipt', 'observed_at', 'expires_at', 'task')


def current(root, relative):
    path = safe_path(root, relative, must_exist=False)
    return read_bytes(path) if path.exists() else None


def content_hash(data):
    return sha256(data) if data is not None else None


def authorize(root, config, project_id, authority, paths):
    """Use ordinary current native Director or confirmed manager authority."""
    exact(authority, AUTHORITY_FIELDS)
    require(type(authority['schema_version']) is int and authority['schema_version'] == 1
            and authority['project_root'] == str(root) and authority['project_id'] == project_id
            and config['project']['id'] == project_id,
            'article_authority_root', 'Use the actual current native owner of this exact project.')
    require(config['publication']['enabled'], 'publication_disabled', 'Ontology publication is disabled.')
    validate_native_observation(authority)
    # Publication can be partially applied. Only unmodified configuration and
    # actual task ownership are needed here. The ontology owner validates graph state.
    from types import SimpleNamespace
    project = SimpleNamespace(root=root, config=config)
    actor = authority['actor_id']
    if authority['actor_kind'] == 'manager':
        validate_manager_binding(project, actor, authority['task'], paths)
        from ontology_authority import task_bytes
        state, _ = task_bytes(root, authority['task']['path'])
        require(decode_json(state)['orchestration']['version'] == 1, 'article_authority_version',
                'Use the selected manager’s supported native owner route.')
        return
    require(authority['task'] is None, 'article_authority_scope', 'Director authority does not impersonate a Task manager.')
    binding = validate_director_binding(project, actor)
    for path in paths:
        require(path == CONFIG or path.startswith(('ONTOLOGY/WIKI/', '.sys4ai/ontology/',
                'control_records/project-commit/', 'control_records/ontology/'))
                or any(within(path, prefix) for prefix in binding['scope']),
                'director_scope', 'The selected action exceeds the Director’s current ontology binding.', path=path)
    for _, _, assignment in active_managers(root):
        require(not any(within(path, scope) or within(scope, path) for path in paths
                        for scope in assignment.get('fit', {}).get('writes', [])),
                'manager_owns_scope', 'An unreconciled manager owns overlapping article files.')


def read_sources(root, article_id, sources):
    scope = f'Research/Problems/{article_id}/'
    require(sources and len(sources) <= 100, 'article_admission_sources', 'Select at most 100 exact reviewed primary references.')
    for ref in sources:
        exact(ref, ('path', 'sha256', 'locator'))
        path = ref['path']
        allowed_source_path(path)
        require(path.startswith(scope) and not any(char in path for char in '*?[]'),
                'article_admission_scope', 'Select an exact ordinary primary file within this article.', path=path)
        data = current(root, path)
        require(data is not None and content_hash(data) == ref['sha256'], 'article_source_changed',
                'The selected primary source no longer matches the review.', path=path)
        check_locator(data, ref['locator'])


def plan(before, sources, graph):
    config = decode_json(before)
    selected = decode_json(before)
    for ref in sources:
        if ref['path'] not in selected['source_allowlist']:
            selected['source_allowlist'].append(ref['path'])
    graph_bytes = None
    if graph and graph not in selected['project_files']:
        graph_bytes = canonical_bytes({'@context': config['context']['path'], '@graph': []})
        selected['project_files'].append(graph)
    return (canonical_bytes(selected) if selected != config else before), graph_bytes


def records(root, receipt, journal, sources, graph):
    """Reopen the known configuration and new-graph pre/postimages."""
    before = journal['before'].encode()
    after, graph_bytes = plan(before, sources, graph)
    changes = []
    if before != after:
        changes.append({'path': CONFIG, 'before_sha256': sha256(before), 'sha256': sha256(after)})
    if graph_bytes is not None:
        changes.append({'path': graph, 'before_sha256': None, 'sha256': sha256(graph_bytes)})
    observed_config = current(root, CONFIG)
    observed_graph = current(root, graph) if graph_bytes is not None else None
    require(observed_config in (before, after) and (graph_bytes is None or observed_graph in (None, graph_bytes)),
            'article_admission_conflict', 'The configuration or graph has a third-state edit. Preserve it.')
    require(journal['changes'] == changes, 'article_admission_changed', 'The accepted admission change record differs.')
    if journal['status'] == 'complete':
        require(observed_config == after and observed_graph == graph_bytes,
                'article_admission_conflict', 'A completed admission differs from its owner readback.')
        return after, graph_bytes
    require(journal['status'] == 'started', 'article_admission_changed', 'Unknown configuration owner state.', path=receipt)
    return after, graph_bytes


def admit(root, identity, sources, graph, authority, *, check_budget):
    """Accept or recover only the frozen configuration delta under its owner lock."""
    article_id = identity['article_id']
    operation = identity['operation_id']
    require(re.fullmatch(r'[a-z0-9][a-z0-9-]{0,79}', article_id) and re.fullmatch(r'ONTART-[a-f0-9]{48}', operation)
            and graph in (None, f'{GRAPH_ROOT}/{article_id}.jsonld'), 'article_admission_scope',
            'Select the exact canonical graph and operation for this accepted article.')
    receipt = f'{RECEIPTS}/{operation}.json'
    paths = [CONFIG, receipt, *([graph] if graph else [])]
    with operation_lock(root, LOCK):
        raw = current(root, CONFIG)
        config = decode_json(raw)
        authorize(root, config, identity['project_id'], authority, paths)
        read_sources(root, article_id, sources)
        stored = current(root, receipt)
        if stored is None:
            after, graph_bytes = plan(raw, sources, graph)
            require(graph_bytes is None or current(root, graph) is None, 'article_graph_unowned',
                    'The unconfigured graph already exists without an accepted configuration intent.', path=graph)
            changes = []
            if raw != after:
                changes.append({'path': CONFIG, 'before_sha256': sha256(raw), 'sha256': sha256(after)})
            if graph_bytes is not None:
                changes.append({'path': graph, 'before_sha256': None, 'sha256': sha256(graph_bytes)})
            journal = {'schema_version': 1, 'status': 'started', 'identity': identity, 'sources': sources,
                       'graph': graph, 'before': raw.decode(), 'changes': changes,
                       'owner': {'actor_id': authority['actor_id'], 'actor_kind': authority['actor_kind'],
                                 'authority_sha256': sha256(canonical_bytes(authority))}}
        else:
            journal = decode_json(stored)
            require(journal['schema_version'] == 1 and journal['identity'] == identity
                    and journal['sources'] == sources and journal['graph'] == graph,
                    'article_admission_changed', 'Retry must retain the original reviewed configuration operation.')
            after, graph_bytes = records(root, receipt, journal, sources, graph)
            if journal['status'] == 'complete':
                return journal, receipt

        candidate = _load_project(root, expected_project_id=identity['project_id'], config=decode_json(after),
                                  overrides={graph: graph_bytes} if graph_bytes is not None else None)
        require(all(ref['status'] == 'current' for ref in candidate.sources), 'article_admission_stale',
                'The selected configuration must reopen the current canonical sources.')
        if stored is None:
            stored = canonical_bytes(journal)
            check_budget()
            atomic_write(root, receipt, stored, None)
        read_sources(root, article_id, sources)
        authorize(root, config, identity['project_id'], authority, paths)
        records(root, receipt, journal, sources, graph)
        if graph_bytes is not None and current(root, graph) is None:
            check_budget()
            atomic_write(root, graph, graph_bytes, None)
        if current(root, CONFIG) != after:
            check_budget()
            atomic_write(root, CONFIG, after, sha256(journal['before'].encode()))
        actual = load_project(root, expected_project_id=identity['project_id'])
        require(actual.config == decode_json(after) and all(ref['status'] == 'current' for ref in actual.sources),
                'article_admission_not_ready', 'The configuration owner could not reopen its exact postimage.')
        journal['status'] = 'complete'
        check_budget()
        atomic_write(root, receipt, canonical_bytes(journal), sha256(stored))
        return journal, receipt
