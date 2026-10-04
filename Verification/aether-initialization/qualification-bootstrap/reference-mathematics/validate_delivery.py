#!/usr/bin/env python3
"""Version-bound mathematics delivery checks; no Task or claim-state authority."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
from run_confined import ROOT, MAXIMA, ConfinementError, admitted_scope, retained_scope, local_path, verify_tool_pin

CHECKPOINTS = ('saved_checkpoint', 'candidate_submission', 'review_handoff', 'final_delivery')
KINDS = ('standalone', 'assembled', 'independent_fragment', 'draft', 'review_note', 'incomplete_note', 'counterexample')
ROLES = ('source', 'fragment', 'macro', 'class', 'bibliography', 'figure', 'code', 'data')
class DeliveryError(ValueError):
    pass

def sha(path):
    value = hashlib.sha256()
    with Path(path).open('rb') as source:
        for chunk in iter(lambda: source.read(65536), b''):
            value.update(chunk)
    return value.hexdigest()

def reference(path):
    p = Path(path)
    return {'path': str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p), 'sha256': sha(p), 'bytes': p.stat().st_size}

def safe_relative(value):
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9_.\-/]+', value):
        raise DeliveryError('path_syntax')
    p = Path(value)
    if p.is_absolute() or any(x in ('', '.', '..') for x in value.split('/')):
        raise DeliveryError('path_escape')
    return p

def check_reference(ref):
    p = Path(ref['path'])
    if not p.is_absolute():
        p = local_path(ROOT / safe_relative(ref['path']), regular=True)
    if not p.is_file() or sha(p) != ref['sha256']:
        raise DeliveryError('dependency_or_output_changed:' + ref['path'])
    if 'bytes' in ref and p.stat().st_size != ref['bytes']:
        raise DeliveryError('size_changed:' + ref['path'])
    return p

def load_manifest(path, binding, *, check_hashes=True, writing=True, admission=None):
    scope = admitted_scope(binding) if writing else retained_scope(binding, admission)
    p = local_path(path, regular=True)
    if not p.is_relative_to(scope):
        raise DeliveryError('manifest_owner_scope')
    m = json.loads(p.read_text())
    required = {'schema_version', 'delivery_id', 'version', 'owner', 'documents', 'excluded', 'delivery_root', 'limits', 'research_roots'}
    if set(m) != required or m['schema_version'] != 1 or m['owner'] != binding:
        raise DeliveryError('manifest_schema_or_owner')
    for key in ('delivery_id', 'version'):
        if not isinstance(m[key], str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,64}', m[key]):
            raise DeliveryError('identity')
    dest = local_path(ROOT / safe_relative(m['delivery_root']))
    if not dest.is_relative_to(scope) or dest == scope:
        raise DeliveryError('delivery_owner_scope')
    if set(m['limits']) != set(MAXIMA):
        raise DeliveryError('resource_profile')
    for k, v in m['limits'].items():
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 < v <= MAXIMA[k]:
            raise DeliveryError('resource_limit')
        if k != 'total_seconds' and not isinstance(v, int):
            raise DeliveryError('integer_resource_limit')
    owner_source = ROOT / admission['path'] if admission else ROOT / binding['task_path']
    task = json.loads(local_path(owner_source, regular=True).read_text())
    reads = task['orchestration']['assignments'][binding['assignment']]['fit']['reads']
    def declared_read(row):
        dep = local_path(ROOT / safe_relative(row['path']), regular=True)
        if not any(dep.is_relative_to(ROOT / r) for r in reads):
            raise DeliveryError('undeclared_task_read')
        if not re.fullmatch('[0-9a-f]{64}', row['sha256']) or row.get('non_secret') is not True:
            raise DeliveryError('dependency_digest_or_nonsecret')
        if check_hashes and sha(dep) != row['sha256']:
            raise DeliveryError('source_stale:' + row['path'])
        return dep
    if not isinstance(m['documents'], list) or not m['documents']:
        raise DeliveryError('documents')
    ids, outputs = set(), set()
    for d in m['documents']:
        fields = {'id', 'kind', 'audience', 'owner', 'source_version', 'problem_refs', 'result_refs', 'entrypoint', 'fragments', 'dependencies', 'expected_pdf', 'argument_status', 'mathematical_review_refs', 'editorial_review_refs', 'bibliography'}
        if set(d) != fields or d['owner'] != binding['assignment'] or d['kind'] not in KINDS:
            raise DeliveryError('document_schema')
        if not re.fullmatch('[A-Za-z0-9_-]{1,64}', d['id']) or d['id'].casefold() in ids:
            raise DeliveryError('document_id_collision')
        ids.add(d['id'].casefold())
        for key in ('audience', 'source_version', 'argument_status'):
            if not isinstance(d[key], str) or not d[key].strip():
                raise DeliveryError('document_context')
        for key in ('problem_refs', 'result_refs', 'mathematical_review_refs', 'editorial_review_refs'):
            if not isinstance(d[key], list) or not all(isinstance(x, str) for x in d[key]):
                raise DeliveryError('review_or_result_refs')
        pdf = safe_relative(d['expected_pdf'])
        if str(pdf) != 'documents/' + d['id'] + '/document.pdf' or str(pdf).casefold() in outputs:
            raise DeliveryError('pdf_collision_or_path')
        outputs.add(str(pdf).casefold())
        logical = {}
        for row in d['dependencies']:
            if set(row) != {'path', 'logical_path', 'sha256', 'role', 'non_secret'} or row['role'] not in ROLES:
                raise DeliveryError('dependency_schema')
            name = str(safe_relative(row['logical_path']))
            if name.casefold() in logical:
                raise DeliveryError('dependency_alias')
            logical[name.casefold()] = row
            declared_read(row)
        if d['entrypoint'].casefold() not in logical or Path(d['entrypoint']).suffix != '.tex':
            raise DeliveryError('entrypoint')
        if any(x.casefold() not in logical or logical[x.casefold()]['role'] != 'fragment' for x in d['fragments']):
            raise DeliveryError('fragments')
        if d['kind'] == 'assembled' and not d['fragments']:
            raise DeliveryError('assembled_fragments')
        if d['kind'] == 'independent_fragment' and (not d['fragments'] or 'wrapper' not in d['entrypoint']):
            raise DeliveryError('fragment_wrapper')
        bib = d['bibliography']
        if bib is not None:
            if set(bib) != {'style', 'databases'} or bib['style'] != 'plain' or not bib['databases']:
                raise DeliveryError('bibliography_profile')
            if any((name + '.bib').casefold() not in logical or logical[(name + '.bib').casefold()]['role'] != 'bibliography' for name in bib['databases']):
                raise DeliveryError('bibliography_dependency')
    if not isinstance(m['excluded'], list):
        raise DeliveryError('exclusion_schema')
    for row in m['excluded']:
        if set(row) != {'path', 'sha256', 'non_secret', 'classification', 'reason', 'assertion_free_review'} or row['classification'] not in ('infrastructure', 'vendor', 'generated_temporary') or not row['reason'] or not row['assertion_free_review']:
            raise DeliveryError('exclusion_review')
        dep = declared_read(row)
        # Conservative obvious-content guard; owner source review remains necessary.
        if dep.suffix in ('.tex', '.sty') and re.search(r'\\begin\s*\{(?:proof|theorem|proposition|lemma|corollary|conjecture|counterexample)\}', dep.read_text()):
            raise DeliveryError('substantive_research_excluded')
    # Inventory independently discovers TEX in declared canonical research roots.
    # Build staging is elsewhere; only individually reviewed exclusions apply here.
    represented = {row['path'] for d in m['documents'] for row in d['dependencies']}
    represented.update(row['path'] for row in m['excluded'])
    if not isinstance(m['research_roots'], list) or not m['research_roots']:
        raise DeliveryError('research_inventory_roots')
    roots = []
    for value in m['research_roots']:
        directory = local_path(ROOT / safe_relative(value))
        if not directory.is_dir() or not any(directory.is_relative_to(ROOT / r) for r in reads):
            raise DeliveryError('research_inventory_scope')
        roots.append(directory)
        for item in directory.rglob('*'):
            if item.suffix.lower() not in ('.tex', '.sty'):
                continue
            item = local_path(item, regular=True)
            if str(item.relative_to(ROOT)) not in represented:
                raise DeliveryError('unrepresented_research_tex:' + str(item.relative_to(ROOT)))
    for d in m['documents']:
        for row in d['dependencies']:
            if Path(row['path']).suffix == '.tex' and not any((ROOT / row['path']).is_relative_to(r) for r in roots):
                raise DeliveryError('tex_outside_declared_research_inventory')
    return m, scope

def inspect_current(manifest_path, binding, record, checkpoint):
    if checkpoint not in CHECKPOINTS:
        raise DeliveryError('checkpoint')
    m, scope = load_manifest(manifest_path, binding, writing=False, admission=record['owner_admission'])
    if record['owner'] != binding:
        raise DeliveryError('record_owner')
    check_reference(record['owner_admission'])
    if record['manifest']['sha256'] != sha(manifest_path):
        raise DeliveryError('manifest_changed')
    for ref in record['implementation'] + [record['tool_profile']]:
        check_reference(ref)
    for tool in record['tools']:
        verify_tool_pin(tool)
    for group in record['trusted_configuration']:
        for ref in group['files']:
            check_reference(ref)
    if len(record['documents']) != len(m['documents']):
        raise DeliveryError('coverage_missing')
    byid = {d['id']: d for d in record['documents']}
    for declared in m['documents']:
        built = byid.get(declared['id'])
        if not built or built['expected_pdf'] != declared['expected_pdf']:
            raise DeliveryError('coverage_document')
        for ref in built['sources'] + built['observed_dependencies'] + built['outputs']:
            check_reference(ref)
        if built['page_count'] != len(built['page_previews']) or built['page_count'] < 1:
            raise DeliveryError('page_coverage')
        for ref in built['page_previews']:
            check_reference(ref)
    for excluded in m['excluded']:
        check_reference(excluded)
    return {'checkpoint': checkpoint, 'hashes_current': True, 'documents': len(m['documents'])}

def freshness(manifest_path, binding, *, checkpoint='saved_checkpoint', record_path=None):
    try:
        # Reading has no live write-lease requirement. A captured actual admission
        # also supports historical generations after subsequent owner transitions.
        source = local_path(manifest_path, regular=True)
        m = json.loads(source.read_text())
        task = json.loads(local_path(ROOT / binding['task_path'], regular=True).read_text())
        candidates = [local_path(ROOT / safe_relative(binding['task_path']).parent / 'artifacts/orchestration/work' / safe_relative(binding['assignment'])),
                      local_path(ROOT / 'Verification/mathematics-initialization' / safe_relative(task['task_id']) / 'work' / safe_relative(binding['assignment']))]
        destination = local_path(ROOT / safe_relative(m['delivery_root']))
        scopes = [scope for scope in candidates if source.is_relative_to(scope) and destination.is_relative_to(scope)]
        if len(scopes) != 1:
            raise DeliveryError('retained_scope')
        scope = scopes[0]
        if record_path is None:
            current = local_path(destination / 'current.json', regular=True)
            pointer = json.loads(current.read_text())
            if pointer['delivery_status'] != 'current':
                raise DeliveryError('previous_output_historical_stale')
            record_path = check_reference(pointer['record'])
        p = local_path(record_path, regular=True)
        if not p.is_relative_to(scope):
            raise DeliveryError('record_scope')
        record = json.loads(p.read_text())
        result = inspect_current(manifest_path, binding, record, checkpoint)
        if record['state'] != 'accepted' or not record.get('layout_review'):
            raise DeliveryError('layout_or_acceptance_pending')
        check_reference(record['layout_review'])
        return {'status': 'current', **result, 'record': reference(p), 'mathematical_status': 'Separate from build/layout freshness; original argument and review references remain authoritative.'}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return {'status': 'stale_or_blocked', 'checkpoint': checkpoint, 'code': str(exc)}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('manifest'); p.add_argument('--binding-json', required=True)
    p.add_argument('--checkpoint', choices=CHECKPOINTS, default=CHECKPOINTS[0]); p.add_argument('--record')
    a = p.parse_args(); result = freshness(ROOT / a.manifest, json.loads(a.binding_json), checkpoint=a.checkpoint, record_path=a.record)
    print(json.dumps(result)); return 0 if result['status'] == 'current' else 78
if __name__ == '__main__':
    raise SystemExit(main())
