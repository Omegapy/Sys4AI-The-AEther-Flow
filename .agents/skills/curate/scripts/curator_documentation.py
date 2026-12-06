"""Descriptive updates use exact ownership; generators and history retain owners."""
from curator_classification import classify_target
from curator_policy import exact, require


def route(ownership, identity, ranges, snapshot, change):
    exact(change, ('kind','old_path','new_path','semantic_review'))
    require(change['kind'] in ('content','rename','interface','governance'), 'documentation_change', 'Select a known change kind.')
    classified=classify_target(ownership,identity,ranges,snapshot)
    if classified['state']!='classified':return classified
    if change['kind']=='governance' or classified['class']=='governance':return {**classified,'route':'protected.review','state':'proposed'}
    if classified['class']=='historical':return {**classified,'route':'task.response-correction','state':'proposed','preserve_original':True}
    if classified['class']=='generated':return {**classified,'state':'proposed','edit_generated_output':False}
    if change['kind'] in ('rename','interface'):
        require(change['semantic_review'] is not None and change['semantic_review'].get('source_sha256')==identity['sha256']
                and change['semantic_review'].get('applicable') is True, 'documentation_semantics', 'Rename/interface claims need exact semantic review.')
        require(change['old_path']==identity['path'] and type(change['new_path']) is str, 'documentation_path', 'Bind the actual old and selected new path.')
    return {**classified,'state':'proposed','change_kind':change['kind'],'canonical_writes':0}


def check_local_links(root, documents):
    """Read selected Markdown links and report exact local path/casing findings."""
    from pathlib import Path
    import os
    import re
    from urllib.parse import unquote,urlsplit
    from curator_integration import read_exact,content_hash
    require(type(documents) is list and len(documents)<=50,'documentation_scope','Select at most 50 documents.')
    root=Path(root).resolve(strict=True);findings=[];sources=[];total=0
    for name in documents:
        raw=read_exact(root,name);total+=len(raw)
        require(total<=8000000,'documentation_scope','Selected document bytes exceed the bounded review.')
        sources.append({'path':name,'sha256':content_hash(raw)})
        for match in re.finditer(r'\[[^\]\n]*\]\(([^)\n]+)\)',raw.decode('utf-8')):
            value=match.group(1).strip();value=value[1:value.index('>')] if value.startswith('<') and '>' in value else value.split()[0] if value else ''
            if not value:continue
            parsed=urlsplit(value)
            if parsed.scheme or parsed.netloc or not parsed.path:continue
            target=(root/name).parent/unquote(parsed.path)
            target=Path(os.path.normpath(target))
            if not target.is_relative_to(root):
                findings.append({'document':name,'target':value,'code':'outside_selected_project'});continue
            current=root;corrected=[];code=None
            for part in target.relative_to(root).parts:
                if not current.is_dir():code='missing_link';break
                names=[entry.name for entry in current.iterdir()]
                if part in names:chosen=part
                else:
                    matches=[entry for entry in names if entry.casefold()==part.casefold()]
                    if len(matches)!=1:code='missing_link';break
                    chosen=matches[0];code='path_casing'
                corrected.append(chosen);current=current/chosen
            if code:findings.append({'document':name,'target':value,'code':code,'actual_path':'/'.join(corrected) if code=='path_casing' else None})
    return {'state':'current' if not findings else 'findings','findings':findings,'sources':sources,
            'canonical_writes':0,'model_calls':0,'scope':'Selected local Markdown paths; semantic descriptions still require source comparison.'}


HTML_OWNERSHIP_PATH = 'document-ownership.json'


def html_path(path):
    from curator_classification import relative
    key = relative(path)
    require(len(path) <= 512 and len(key.split('/')) <= 24 and '.git' not in key.split('/')
            and not any(ord(c) < 32 for c in path), 'html_scope', 'Expected a bounded project path.')
    return path


def html_scope(paths, scopes):
    scopes = [html_path(scope) for scope in scopes]
    for path in paths:
        html_path(path)
        require(any(path == scope or path.startswith(scope + '/') for scope in scopes),
                'html_scope', 'A selected HTML input or output is outside the operation paths.')


def read_html_ref(root, ref, scopes):
    from curator_integration import content_hash, read_exact
    from curator_policy import sha

    exact(ref, ('path', 'sha256'))
    sha(ref['sha256'])
    html_scope([ref['path']], scopes)
    raw = read_exact(root, ref['path'], missing=True)
    require(content_hash(raw) == ref['sha256'], 'html_source_changed',
            'A selected HTML input is missing or changed.')
    return raw


def _closed_stage(root, stage, files):
    import os
    from pathlib import PurePosixPath
    from curator_confinement import file_snapshot, parent_descriptor
    from curator_integration import content_hash

    directories = {}
    for name in files:
        path = PurePosixPath(stage, name)
        while str(path) != stage:
            directories.setdefault(str(path.parent), set()).add(path.name)
            path = path.parent
    for directory, names in directories.items():
        with parent_descriptor(root, directory + '/bundle-result.json') as (fd, _):
            seen = set()
            with os.scandir(fd) as contents:
                for item in contents:
                    require(item.name in names, 'html_stage_membership', 'Staged bundle contains an unselected path.')
                    seen.add(item.name)
            require(seen == names, 'html_stage_membership', 'Staged bundle is missing a selected path.')
    for name, raw in files.items():
        observed = file_snapshot(root, stage + '/' + name, len(raw))
        require(observed['size'] == len(raw) and observed['sha256'] == content_hash(raw),
                'html_stage_changed', 'Staged file differs from its exact generated member.')


def _html_bundle(*, root, candidate_id, recipe, ownership_sha256, renderer, paths, cost, selection, bundle):
    from pathlib import PurePosixPath
    from time import monotonic
    from curator_classification import classify_html_members
    from curator_integration import content_hash
    from curator_policy import PolicyError, canonical, decode

    start = monotonic()
    ownership = {'path': HTML_OWNERSHIP_PATH, 'sha256': ownership_sha256}
    if bundle is not None:
        selected_receipt = read_html_ref(root, bundle, paths)
        receipt_path = PurePosixPath(bundle['path'])
        require(receipt_path.name == 'bundle-result.json' and len(receipt_path.parts) > 1,
                'html_stage_membership', 'Select the exact receipt within a scoped candidate directory.')
        stage = str(receipt_path.parent)
    config = read_html_ref(root, recipe, paths)
    trusted_map = decode(read_html_ref(root, ownership, paths))
    try:
        request = renderer.provenance.read_manifest(config)
        entries = [*request['pages'], request['collection']]
        require(all(entry['project_id'] == selection['project_id'] for entry in entries),
                'html_project', 'Every selected HTML document must bind the current project.')
        content_snapshots = [{'id': entry['id'], 'snapshot': entry['build']['snapshot']} for entry in entries]
        dependencies = [row['ref']['path'] for entry in entries for row in entry['build']['dependencies']]
        html_scope(dependencies, paths)
        files, receipt = renderer.build_bundle(root, request)
    except (ValueError, OSError, KeyError, TypeError, RecursionError, AttributeError) as exc:
        if isinstance(exc, PolicyError):
            raise
        raise PolicyError('html_build_held', 'The selected build failed offline profile or source validation.') from exc

    report = canonical(receipt) + b'\n'
    total = sum(len(raw) for raw in files.values()) + len(report)
    require(total <= cost['candidate_bytes'], 'bounds_exhausted', 'HTML bundle exceeds the selected byte allowance.')
    targets = classify_html_members(trusted_map, files)
    html_scope([row['path'] for row in targets], paths)
    require(receipt['files'] == [{'path': name, 'sha256': content_hash(raw)} for name, raw in sorted(files.items())],
            'html_members', 'Builder receipt must bind every exact portable file.')
    if bundle is not None:
        require(report == selected_receipt, 'html_candidate_changed', 'Staged receipt differs from the exact rebuilt bundle.')
        staged = {**files, 'bundle-result.json': report}
        html_scope([stage + '/' + name for name in staged], paths)
        _closed_stage(root, stage, staged)
    read_html_ref(root, recipe, paths)
    read_html_ref(root, ownership, paths)
    require(monotonic() - start <= cost['work_seconds'], 'bounds_exhausted',
            'HTML lookup exceeded the selected work allowance.')
    return {
        'schema_version': 1, 'candidate_id': candidate_id,
        'state': 'pending_review' if bundle is None else 'validated',
        'bundle_sha256': content_hash(report), 'bundle_bytes': total,
        'files': receipt['files'], 'targets': targets, 'recipe': recipe, 'ownership': ownership,
        'review_state': 'pending_review', 'canonical_writes': 0, 'model_calls': 0,
        'project_id': selection['project_id'], 'content_snapshots': content_snapshots, 'stage_receipt': bundle,
        'wake': selection['wake'], 'head': selection['head'], 'policy_sha256': selection['policy_sha256'],
        'task_binding': selection['task_binding'],
    }


def html_candidate(*, root, candidate_id, recipe, ownership_sha256, renderer, paths, cost, selection):
    """Calculate exact candidate bytes and owner members without writing a stage."""
    return _html_bundle(root=root, candidate_id=candidate_id, recipe=recipe, ownership_sha256=ownership_sha256,
                        renderer=renderer, paths=paths, cost=cost, selection=selection, bundle=None)


def html_validate(*, root, candidate_id, recipe, ownership_sha256, renderer, paths, cost, selection, bundle):
    """Rebuild and check the complete staged candidate against the current profile."""
    return _html_bundle(root=root, candidate_id=candidate_id, recipe=recipe, ownership_sha256=ownership_sha256,
                        renderer=renderer, paths=paths, cost=cost, selection=selection, bundle=bundle)
