"""Stage an encoding-only candidate; no installed or canonical writes."""
from pathlib import Path
import ast
import difflib
import hashlib
import json

ROOT = Path.cwd()
BASE = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5'
STAGE = BASE / 'task-encoding-performance-r1381-v1'
SOURCE = ROOT / '.agents/skills/agent-task/scripts/task_state.py'
TASK = ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
PLAN = ROOT / 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'

def ref(path):
    data = path.read_bytes()
    return {'path': path.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data)}

assert ref(SOURCE)['sha256'] == '2919cdce07167ce98018d1a03de48dad293a7c409cf21f3f470ac99cf95cc246'
assert ref(TASK)['sha256'] == '7c313ca60d4e4171cbac2deb2f3f43dcc184576755c7bac2c098ad37a31ff167'
assert ref(PLAN)['sha256'] == 'b736aa659129d75e6f037a0dd475838885f0439681a121b3b771404eb9f1d4e5'
before = SOURCE.read_text()
old = '''def task_json_encoding(state: dict[str, Any]) -> str:
    """Choose canonical formatting without recursive capacity or ancestry checks."""
    content = json_text(state)
    if len(content.encode("utf-8")) <= TASK_ENCODING_CUTOVER_BYTES:
        return content
    return json.dumps(state, ensure_ascii=False, separators=(",", ":")) + "\\n"
'''
new = '''def _plain_encoding_tree(value: Any) -> bool:
    """Limit the shortcut to shallow built-in JSON trees with ample stack space.

    This is eligibility only: aliases, deep trees and custom values still use
    the original encoder, including its existing output and error behavior.
    """
    frame = sys._getframe()
    frames = 0
    while frame is not None:
        frames += 1
        frame = frame.f_back
    if sys.getrecursionlimit() - frames < 256:
        return False
    seen: set[int] = set()
    stack = [iter((value,))]
    while stack:
        try:
            item = next(stack[-1])
        except StopIteration:
            stack.pop()
            continue
        kind = type(item)
        if kind in (str, int, float, bool, type(None)):
            continue
        if kind not in (dict, list) or len(stack) > 32 or id(item) in seen:
            return False
        seen.add(id(item))
        if kind is dict:
            if any(type(key) is not str for key in item):
                return False
            stack.append(iter(item.values()))
        else:
            stack.append(iter(item))
    return True


def task_json_encoding(state: dict[str, Any]) -> str:
    """Choose canonical formatting without recursive capacity or ancestry checks."""
    compact = None
    if _plain_encoding_tree(state):
        try:
            compact = json.dumps(state, ensure_ascii=False, separators=(",", ":")) + "\\n"
            # Compact UTF-8 is a lower bound on indent=2 UTF-8, including LF.
            if len(compact.encode("utf-8")) > TASK_ENCODING_CUTOVER_BYTES:
                return compact
        except (TypeError, ValueError, OverflowError, RecursionError, UnicodeError):
            # Preserve the original pretty-first error, including its position.
            compact = None
    content = json_text(state)
    if len(content.encode("utf-8")) <= TASK_ENCODING_CUTOVER_BYTES:
        return content
    return compact if compact is not None else json.dumps(state, ensure_ascii=False, separators=(",", ":")) + "\\n"
'''
assert before.count(old) == 1
after = before.replace(old, new)
ast.parse(after)
STAGE.mkdir(exist_ok=False)
for name, data in [('task_state.before.py', before), ('task_state.candidate.py', after), ('encoding.diff', ''.join(difflib.unified_diff(before.splitlines(True), after.splitlines(True), fromfile='installed/task_state.py', tofile='staged/task_state.py')))]:
    with (STAGE / name).open('x') as stream:
        stream.write(data)
manifest = {
    'status': 'staged_only_unexecuted', 'scope': 'Encoding fast path only; no installed or canonical mutation.',
    'source': ref(SOURCE), 'task': ref(TASK), 'plan': ref(PLAN),
    'candidate': ref(STAGE / 'task_state.candidate.py'), 'preimage_copy': ref(STAGE / 'task_state.before.py'),
    'diff': ref(STAGE / 'encoding.diff'), 'preparer': ref(Path(__file__)),
    'unchanged': ['All capacity values, policy, ancestry, identity, writer and generation checks',
                  'All state validation and canonical ordering', 'All guards, independent snapshots, locks, rechecks and limits',
                  'orchestration_state.py, scientific inputs, candidate bytes and native profiles'],
    'next': 'Finite extracted-function byte/error/boundary equivalence and actual pure-helper timing. Normal owner publication route remains separate.'
}
with (STAGE / 'manifest.json').open('x') as stream:
    json.dump(manifest, stream, indent=2); stream.write('\n')
print(json.dumps({'status': 'staged_only', 'manifest': ref(STAGE / 'manifest.json'), 'candidate': manifest['candidate'], 'diff': manifest['diff']}))
