"""Select documentation work from admitted inputs and bounded committed Git observations."""

from copy import copy
from dataclasses import dataclass
from hashlib import new as object_hash, sha256
import json
import time

from change_journal import DocumentationJournal, make_work, validate_scope, validate_snapshot
from curator_events import decode_documentation_wake, git_oid
from curator_git import LocalGit
from curator_policy import PolicyError, canonical, digest, exact, require, sha
from provenance import (
    _path_aliases, candidate_bytes, dependency_changes, read_manifest, validate_manifest,
)
from source_resolver import MAX_BLOB_BYTES, MAX_REFS, MAX_TOTAL_BYTES, RecordError, exact_ref

SELECTION_FIELDS = ('schema_version', 'scope', 'initial_snapshot', 'policy_sha256',
                    'owner_selection_sha256', 'build_request_sha256', 'manifest_sha256s', 'origins')
ORIGINS = ('committed', 'pinned', 'historical_absent', 'generated')
CHECKS = {
    'scientific': ['correspondence', 'output', 'links', 'accessibility', 'visual'],
    'render': ['output', 'links', 'accessibility', 'visual'],
    'integrity': ['identity', 'links'],
}


@dataclass(frozen=True)
class DependencyIndex:
    """Immutable input to the trusted reconciliation entry point."""

    selection_sha256: str
    catalogue_sha256: str
    _data: bytes

    def read(self):
        return json.loads(self._data)


def _selection(value):
    exact(value, SELECTION_FIELDS)
    require(type(value['schema_version']) is int and value['schema_version'] == 1,
            'documentation_selection', 'Unknown documentation selection version.')
    validate_scope(value['scope'])
    validate_snapshot(value['initial_snapshot'], value['scope']['branch'])
    for key in ('policy_sha256', 'owner_selection_sha256', 'build_request_sha256'):
        sha(value[key])
    require(type(value['manifest_sha256s']) is dict and 1 < len(value['manifest_sha256s']) <= 25,
            'documentation_selection', 'Select one bounded collection and its exact page manifests.')
    for wanted in value['manifest_sha256s'].values():
        sha(wanted)
    require(type(value['origins']) is dict and 0 < len(value['origins']) <= MAX_REFS,
            'documentation_selection', 'Select a bounded exact dependency roster.')
    for path, row in value['origins'].items():
        _path(path)
        require(type(row) is dict and row.get('kind') in ORIGINS,
                'documentation_origin', 'A selected path needs a known origin.')
        historical = row['kind'] == 'historical_absent'
        exact(row, ('kind', 'evidence') if historical else ('kind',))
        if historical:
            exact_ref(row['evidence'])
    _path_aliases(value['origins'])


def _path(path):
    exact_ref({'path': path, 'sha256': '0' * 64})
    require(all(part.casefold() != '.git' for part in path.split('/')),
            'documentation_path', 'Git metadata cannot be a documentation input.')


def _read_pinned(raw, expected, code):
    require(type(raw) is bytes and len(raw) <= MAX_BLOB_BYTES and sha256(raw).hexdigest() == expected,
            code, 'Selected bytes are unavailable or differ from their exact pin.')
    return raw


def _add_pin(pins, path, wanted):
    _path(path)
    sha(wanted)
    require(pins.setdefault(path, wanted) == wanted, 'documentation_mixed_pin',
            'One exact path has conflicting selected byte versions.')


def _request_entries(request):
    exact(request, ('schema_version', 'pages', 'collection'))
    require(type(request['schema_version']) is int and request['schema_version'] == 1
            and type(request['pages']) is list and 0 < len(request['pages']) <= 24,
            'documentation_build_request', 'Expected the supported bounded build recipe.')
    entries = {}
    for entry in [*request['pages'], request['collection']]:
        exact(entry, ('id', 'project_id', 'entrypoint', 'build', 'editorial', 'assets'))
        require(type(entry['id']) is str and entry['id'] not in entries,
                'documentation_build_request', 'The build recipe repeats a document identity.')
        entries[entry['id']] = entry
    return entries


def _source_packet(manifest, admitted_bytes):
    for row in manifest['build']['dependencies']:
        if row['kind'] == 'resolver_packet':
            ref = row['ref']
            return _read_pinned(admitted_bytes.get(ref['path']), ref['sha256'], 'documentation_source_packet')
    return None


def _tree_of_inputs(manifest, entry):
    dependencies = {row['id']: row for row in manifest['build']['dependencies']}
    claims = {row['id']: row for row in manifest['build'].get('claims', [])}
    assumptions = {row['id']: row for row in manifest['build'].get('assumptions', [])}
    figures = {}
    output_assets = {row['ref']['path'] for row in manifest['outputs']['files'] if row['kind'] == 'asset'}
    require(type(entry['assets']) is dict and set(entry['assets']) == output_assets,
            'documentation_figure_assets', 'The build recipe asset mapping differs from the selected outputs.')
    require(all(dependencies.get(key, {}).get('kind') == 'asset' for key in entry['assets'].values()),
            'documentation_figure_assets', 'A generated figure needs a declared asset dependency.')
    for figure in manifest['build'].get('figures', []):
        keys = {entry['assets'][figure['output']]}
        keys.update(point['dependency'] for point in figure['locations'])
        required_assumptions = set()
        for identity in figure['claims']:
            claim = claims[identity]
            keys.update(claim['evidence'])
            keys.update(point['dependency'] for point in claim['locations'])
            required_assumptions.update(claim.get('assumptions', ()))
        pending = list(required_assumptions)
        while pending:
            assumption = assumptions[pending.pop()]
            keys.add(assumption['source'])
            new = set(assumption['depends_on']) - required_assumptions
            required_assumptions.update(new)
            pending.extend(new)
        # The manifest validator has checked the dependency graph.
        pending = list(keys)
        while pending:
            new = set(dependencies[pending.pop()]['depends_on']) - keys
            keys.update(new)
            pending.extend(new)
        figures[figure['id']] = sorted(keys)
    return figures


def build_index(*, selection, manifests, build_request, admitted_bytes):
    """Reopen the selected recipe, evidence and immutable provenance into a reverse index.

    Manifests and recipe are exact source bytes. Admitted byte entries use checkout-relative
    paths and include the pinned inputs, resolver packets, and selected output bytes.
    """
    _selection(selection)
    require(type(manifests) is dict and manifests.keys() == selection['manifest_sha256s'].keys(),
            'documentation_manifest_roster', 'The exact selected manifest roster is required.')
    require(type(admitted_bytes) is dict and len(admitted_bytes) <= 256
            and all(type(raw) is bytes and len(raw) <= MAX_BLOB_BYTES for raw in admitted_bytes.values())
            and sum(map(len, admitted_bytes.values())) <= MAX_TOTAL_BYTES,
            'documentation_admission_bound', 'The admitted byte set exceeds the selected bounds.')
    for path in admitted_bytes:
        _path(path)
    _path_aliases(set(admitted_bytes) | selection['origins'].keys())
    request = read_manifest(_read_pinned(build_request, selection['build_request_sha256'], 'documentation_build_request'))
    entries = _request_entries(request)
    require(entries.keys() == manifests.keys(), 'documentation_manifest_roster',
            'The build recipe and admitted manifest roster differ.')
    values = {key: read_manifest(_read_pinned(raw, selection['manifest_sha256s'][key],
                                               'documentation_manifest_pin'))
              for key, raw in manifests.items()}
    collection_id = request['collection']['id']
    pages = {key: value for key, value in values.items() if key != collection_id}
    pins, by_path, member_paths, source_packets, counts = {}, {}, {}, {}, {}
    required_sources = set()
    info, rebuild = {}, {}
    for key, value in values.items():
        entry = entries[key]
        require(type(value) is dict and value.get('id') == key
                and value.get('kind') == ('collection' if key == collection_id else 'page')
                and value.get('project_id') == entry['project_id'] == selection['scope']['project_id'],
                'documentation_manifest_identity', 'The selected manifest changes its registered identity.')
        validate_manifest(value, pages=pages if key == collection_id else None)
        build = value['build']
        require(build.get('snapshot') == selection['initial_snapshot']['commit']
                and {name: part for name, part in build.items() if name != 'members'} == entry['build']
                and entry['editorial'] in build.get('editorial', ()),
                'documentation_build_identity', 'The selected manifest and admitted recipe disagree.')
        outputs = value['outputs']
        require(outputs.get('entrypoint') == entry['entrypoint'], 'documentation_build_identity',
                'The selected build entrypoint differs.')
        output_bytes = {row['ref']['path']: admitted_bytes.get(row['ref']['path'])
                        for row in outputs.get('files', ())}
        packet = _source_packet(value, admitted_bytes)
        checked = validate_manifest(value, pages=pages if key == collection_id else None,
                                    source_packet_bytes=packet, output_bytes=output_bytes)
        source_packets[key] = checked['source_packet_observation']
        counts[key] = len(build['dependencies'])
        info[key] = {'candidate_sha256': checked['candidate_sha256'],
                     'figures': _tree_of_inputs(value, entry)}
        rebuild[key] = digest([1, selection['build_request_sha256'], checked['build_sha256'],
                               checked['candidate_sha256'], value['outputs']])
        for dep in build['dependencies']:
            ref = dep['ref']
            _add_pin(pins, ref['path'], ref['sha256'])
            by_path.setdefault(ref['path'], set()).add(key)
            if dep['kind'] == 'source':
                required_sources.add(ref['path'])
    for member in values[collection_id]['build']['members']:
        page = pages[member['id']]
        for role in ('candidate', 'entrypoint'):
            ref = member[role]
            path = ref['path']
            require(path not in by_path and path not in member_paths, 'documentation_member_path',
                    'An integrity target overlaps another selected path.')
            _add_pin(pins, path, ref['sha256'])
            raw = _read_pinned(admitted_bytes.get(path), ref['sha256'], 'documentation_member_bytes')
            if role == 'candidate':
                require(raw == candidate_bytes(page), 'documentation_member_bytes',
                        'The selected member must use the exact immutable candidate bytes.')
            member_paths[path] = member['id']
    require(pins.keys() == selection['origins'].keys(), 'documentation_origin',
            'Every selected dependency and member path needs one origin.')
    for path, origin in selection['origins'].items():
        kind = origin['kind']
        require((path in member_paths) == (kind == 'generated'), 'documentation_origin',
                'Member paths are reserved for generated integrity observations.')
        require(path not in required_sources or kind == 'committed', 'documentation_origin',
                'A declared source needs an exact committed origin.')
        if kind == 'pinned':
            _read_pinned(admitted_bytes.get(path), pins[path], 'documentation_input_pin')
        if kind == 'historical_absent':
            evidence = origin['evidence']
            require(selection['origins'].get(evidence['path'], {}).get('kind') == 'committed'
                    and pins.get(evidence['path']) == evidence['sha256']
                    and all(
                        any(dep['kind'] == 'owner_evidence' and dep['ref'] == evidence
                            for dep in values[doc]['build']['dependencies'])
                        and any(dep['kind'] == 'owner_evidence' and dep['ref']['path'] == path
                                for dep in values[doc]['build']['dependencies'])
                        for doc in by_path[path]),
                    'documentation_historical_evidence', 'Historical absence lacks independent committed owner evidence.')
    identity = {key: selection[key] for key in SELECTION_FIELDS if key != 'manifest_sha256s'}
    catalogue = digest([identity, {key: row['candidate_sha256'] for key, row in info.items()}, pins])
    return DependencyIndex(digest(selection), catalogue, canonical({
        'pins': pins, 'by_path': {path: sorted(docs) for path, docs in by_path.items()},
        'member_paths': member_paths, 'collection': collection_id, 'manifests': values,
        'documents': info, 'manifest_sha256s': selection['manifest_sha256s'],
        'source_packets': source_packets, 'dependency_counts': counts, 'rebuild_keys': rebuild,
    }))


class _GitObservations:
    """Use one pinned local executor and a shared deadline/byte budget."""

    def __init__(self, git):
        self.git = git
        self.deadline = time.monotonic() + git.max_seconds
        self.remaining = MAX_TOTAL_BYTES
        self.cache = {}
        # LocalGit.head uses several subprocesses. Apply the shared deadline
        # between them without changing the caller's selected observer.
        self.observer = copy(git)
        self.observer._run = self.run
        self.algorithm = self.run('rev-parse', '--show-object-format').strip().decode('ascii')
        require(self.algorithm in ('sha1', 'sha256'), 'documentation_object_format',
                'Unsupported Git object format.')
        self.width = {'sha1': 40, 'sha256': 64}[self.algorithm]

    def check_time(self):
        require(time.monotonic() < self.deadline, 'documentation_git_timeout',
                'The selected committed observation exceeded its shared deadline.')

    def run(self, *args, **kwargs):
        self.check_time()
        value = self.git._run(*args, **kwargs)
        self.check_time()
        return value

    def head(self):
        self.check_time()
        value = self.observer.head()
        self.check_time()
        return value

    def ancestor(self, previous, current):
        for oid in (previous, current):
            git_oid(oid)
            require(len(oid) == self.width, 'documentation_object_format',
                    'An endpoint has the wrong Git object format.')
        if previous == current:
            return True
        self.check_time()
        result = self.observer.is_ancestor(previous, current)
        self.check_time()
        return result

    def observe(self, snapshot, paths):
        commit, tree = snapshot['commit'], snapshot['tree']
        require(len(commit) == self.width and len(tree) == self.width
                and self.run('rev-parse', '--verify', commit + '^{commit}').strip().decode('ascii') == commit
                and self.run('rev-parse', '--verify', commit + '^{tree}').strip().decode('ascii') == tree,
                'documentation_snapshot', 'The exact Git commit and tree do not match the observation.')
        raw = self.run('--literal-pathspecs', 'ls-tree', '-lz', '--full-tree', commit, '--', *paths)
        fields = raw.split(b'\0')
        require(fields[-1] == b'', 'documentation_git_output', 'Expected a complete NUL-delimited Git inventory.')
        result = {}
        for field in fields[:-1]:
            header, tab, name = field.partition(b'\t')
            path = name.decode('ascii')
            cols = header.split()
            require(tab and path in paths and path not in result and len(cols) == 4,
                    'documentation_git_output', 'Git returned an unexpected or duplicate selected path.')
            mode, kind, oid, size_raw = cols
            require(mode in (b'100644', b'100755') and kind == b'blob' and size_raw.isdigit(),
                    'documentation_git_leaf', 'A selected path must resolve to an available regular blob.')
            oid = oid.decode('ascii')
            git_oid(oid)
            require(len(oid) == self.width, 'documentation_object_format', 'Git used the wrong object format.')
            size = int(size_raw)
            result[path] = {'mode': mode.decode('ascii'), 'oid': oid, 'sha256': self._blob(oid, size)}
        return {path: result.get(path) for path in sorted(paths)}

    def _blob(self, oid, size):
        if oid not in self.cache:
            require(size <= min(MAX_BLOB_BYTES, self.remaining, self.git.max_bytes),
                    'documentation_blob_bound', 'Selected committed bytes exceed their byte bound.')
            raw = self.run('cat-file', 'blob', oid)
            header = b'blob ' + str(size).encode('ascii') + b'\0'
            git_hash = object_hash(self.algorithm, header)
            git_hash.update(raw)
            require(len(raw) == size and git_hash.hexdigest() == oid,
                    'documentation_blob_identity', 'Committed blob size or object identity differs.')
            self.remaining -= size
            self.cache[oid] = (size, sha256(raw).hexdigest())
        seen_size, content = self.cache[oid]
        require(seen_size == size, 'documentation_blob_identity', 'A reused blob has inconsistent size.')
        return content


def _validate_observed(selection, data, observed, *, initial):
    for path, row in observed.items():
        origin = selection['origins'][path]['kind']
        wanted = data['pins'][path]
        content = row['sha256'] if row is not None else None
        if origin == 'committed':
            require(row is not None, 'documentation_source_missing', 'A required committed source is missing.')
            require(not initial or content == wanted, 'documentation_source_pin',
                    'A committed source differs from the admitted baseline.')
        elif origin == 'pinned':
            require(content in (None, wanted), 'documentation_origin_changed',
                    'Different committed bytes appeared at an independently admitted build path.')
        elif origin == 'historical_absent':
            require(row is None, 'documentation_origin_changed',
                    'A previously absent historical locator needs new owner admission.')
        elif initial:
            require(content in (None, wanted), 'documentation_member_bytes',
                    'An initial generated member differs from its admitted identity.')


def _work_kind(deps):
    deps = tuple(deps)
    if any(row['impact'] in ('scientific', 'editorial') or row['kind'] in ('owner_evidence', 'resolver_packet')
           for row in deps):
        return 'scientific'
    if any(row['impact'] == 'render' for row in deps):
        return 'render'
    return 'integrity'


def _data_sha(row, fallback=None):
    return row['sha256'] if row is not None else fallback


def _work_for(selection, data, manifest, target, kind, inputs):
    return make_work(selection['scope'], selection['owner_selection_sha256'], target=target,
                     kind=kind, input_sha256=digest([data['documents'][manifest]['candidate_sha256'], inputs]),
                     previous_candidate_sha256=data['documents'][manifest]['candidate_sha256'],
                     correspondence_eligible=kind != 'scientific', checks=CHECKS[kind])


def _select_work(selection, data, before, after, changes, active):
    changed_paths = {row['path'] for row in changes}
    implicated = {doc for path in changed_paths for doc in data['by_path'].get(path, ())}
    affected_members = {data['member_paths'][path] for path in changed_paths & data['member_paths'].keys()}
    implicated |= affected_members
    collection = data['collection']
    if implicated - {collection}:
        implicated.add(collection)
    selected = {}
    targets = set()
    member_drift = {
        path: row for path, row in after.items() if path in data['member_paths']
        and ((row is not None and row['sha256'] != data['pins'][path])
             or (row is None and before[path] is not None))
    }

    def observed_pin(path):
        return _data_sha(after[path], data['pins'][path])

    for identity in sorted(implicated - {collection}):
        manifest = data['manifests'][identity]
        deps = {row['id']: row for row in manifest['build']['dependencies']}
        pins = {row['ref']['path']: observed_pin(row['ref']['path']) for row in deps.values()}
        delta = dependency_changes(manifest, pins)
        direct = set(delta['changed'])
        own_members = {path: row for path, row in member_drift.items() if data['member_paths'][path] == identity}
        target = f'page:{identity}'
        targets.add(target)
        if direct or own_members:
            kind = _work_kind(deps[key] for key in direct) if direct else 'integrity'
            # Use all current selected inputs for the exact work and only direct impacts for the review class.
            selected[target] = _work_for(selection, data, identity, target, kind, [pins, own_members])
        elif target in active and not (set(pins) | set(data['member_paths'])) & changed_paths:
            selected[target] = active[target]['work']
        for figure_id, figure_deps in data['documents'][identity]['figures'].items():
            figure_target = f'figure:{identity}:{figure_id}'
            targets.add(figure_target)
            if direct.intersection(figure_deps):
                record_rows = [deps[key] for key in sorted(direct.intersection(figure_deps))]
                figure_pins = {deps[key]['ref']['path']: pins[deps[key]['ref']['path']] for key in figure_deps}
                selected[figure_target] = _work_for(selection, data, identity, figure_target,
                                                    _work_kind(record_rows), figure_pins)
    if collection in implicated:
        target = f'collection:{collection}'
        targets.add(target)
        manifest = data['manifests'][collection]
        pins = {row['ref']['path']: observed_pin(row['ref']['path']) for row in manifest['build']['dependencies']}
        own = dependency_changes(manifest, pins)
        member_status = {}
        for member in manifest['build']['members']:
            page_key = f"page:{member['id']}"
            work = selected.get(page_key)
            if page_key not in targets and page_key in active:
                work = active[page_key]['work']
            if work is not None:
                member_status[member['id']] = work['work_sha256']
        if own['changed'] or member_status or member_drift:
            kind = 'render' if 'render' in own['impacts'] else 'integrity'
            selected[target] = _work_for(selection, data, collection, target, kind, [pins, member_status, member_drift])
    return targets, selected


def _decisions(active, affected, selected):
    decisions, new, superseded = [], [], []
    for target in sorted(affected):
        prior = active.get(target)
        next_work = selected.get(target)
        old = prior['work'] if prior else None
        if next_work is None and old is None:
            continue
        key = next_work['obligation_id'] if next_work else None
        disposition = 'clear' if next_work is None else 'retain' if next_work == old else 'create'
        decisions.append({'target': target, 'obligation_id': key, 'disposition': disposition})
        if disposition == 'retain':
            continue
        if old:
            superseded.append({'target': target, 'obligation_id': old['obligation_id'], 'successor_id': key})
        if next_work:
            new.append(next_work)
    return decisions, new, superseded


def _wake(journal, event_ref, selection):
    if event_ref is not None:
        scope = {**selection['scope'], 'policy_sha256': selection['policy_sha256']}
        return decode_documentation_wake(journal.read_wake(event_ref), scope=scope)
    return None


def _result(state, reason, current, wake):
    last = current['latest_discovery']
    return {'state': state, 'reason': reason, 'discovery': last['reference'] if last else None,
            'head_sha256': current['head_sha256'], 'pending': current['pending'],
            'wake': wake, 'model_calls': 0, 'content_writes': 0, 'memory_writes': 0}


def reconcile_documentation(*, selection, index, git, journal, event_ref=None):
    """Observe the selected branch and append one bound discovery, including missed signals."""
    current = None
    wake = None
    try:
        _selection(selection)
        require(isinstance(index, DependencyIndex) and index.selection_sha256 == digest(selection),
                'documentation_selection_changed', 'The reverse index belongs to another admission.')
        require(isinstance(git, LocalGit) and isinstance(journal, DocumentationJournal)
                and journal.scope == selection['scope']
                and str(git.root) == journal.scope['coordination_root']
                and git.repository_id == journal.scope['repository_id'],
                'documentation_scope', 'The installed observers do not share the selected checkout and stream.')
        current = journal.read()
        wake = _wake(journal, event_ref, selection)
        latest = current['latest_discovery']
        old = latest['record'] if latest else None
        if old:
            require(old['catalogue_sha256'] == index.catalogue_sha256
                    and old['policy_sha256'] == selection['policy_sha256']
                    and old['owner_selection_sha256'] == selection['owner_selection_sha256'],
                    'documentation_selection_changed', 'Existing work awaits exact owner reconciliation.')
        previous = old['to'] if old else selection['initial_snapshot']
        reader = _GitObservations(git)
        observed = reader.head()
        validate_snapshot(observed, selection['scope']['branch'])
        require(reader.ancestor(previous['commit'], observed['commit']),
                'documentation_history', 'The current head has no proven forward history from the bound observation.')
        if wake:
            require(reader.ancestor(wake['commit'], observed['commit'])
                    and (wake['previous_commit'] is None or reader.ancestor(wake['previous_commit'], wake['commit'])),
                    'documentation_wake_history', 'The advisory endpoints do not belong to the selected history.')
        data = index.read()
        paths = frozenset(data['pins'])
        before = reader.observe(previous, paths)
        _validate_observed(selection, data, before, initial=old is None)
        if old:
            require(digest(before) == old['observation_sha256'], 'documentation_observation_changed',
                    'The previously admitted committed observation cannot be reopened.')
        after = before if previous == observed else reader.observe(observed, paths)
        _validate_observed(selection, data, after, initial=False)
        require(reader.head() == observed, 'documentation_head_changed',
                'The selected branch moved during committed observation.')
        if old and previous == observed:
            return _result('unchanged', 'exact_discovery_reopened', current, wake)
        changes = [{'path': path, 'before': before[path], 'after': after[path]}
                   for path in before if before[path] != after[path]]
        affected, selected = _select_work(selection, data, before, after, changes, current['active'])
        decisions, work, superseded = _decisions(current['active'], affected, selected)
        record = {'previous_discovery_sha256': latest['reference']['sha256'] if latest else None,
                  'from': previous, 'to': observed,
                  'catalogue_sha256': index.catalogue_sha256, 'policy_sha256': selection['policy_sha256'],
                  'owner_selection_sha256': selection['owner_selection_sha256'],
                  'observation_sha256': digest(after), 'changes': changes, 'decisions': decisions,
                  'work': work, 'superseded': superseded}
        require(reader.head() == observed, 'documentation_head_changed',
                'The selected branch moved before admission of the observation.')
        try:
            ref = journal.append_discovery(current['head_sha256'], record)
        except OSError as error:
            raise PolicyError('documentation_discovery_publication_unconfirmed',
                              'Reopen the committed stream before retrying discovery.') from error
        result = _result('discovered', 'affected_work' if work else 'no_new_work', journal.read(), wake)
        result.update(reference=ref, changes=changes, decisions=decisions, work=work, superseded=superseded)
        return result
    except PolicyError as error:
        reason = error.code
    except (RecordError, ValueError):
        reason = 'documentation_invalid_input'
    except OSError:
        reason = 'documentation_observation_unavailable'
    state = current if current is not None else {'head_sha256': None, 'latest_discovery': None, 'pending': []}
    return _result('held', reason, state, wake)
