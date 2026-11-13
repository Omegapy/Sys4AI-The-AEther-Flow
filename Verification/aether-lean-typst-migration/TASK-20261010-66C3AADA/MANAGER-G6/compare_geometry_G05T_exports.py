"""Compare the exact selected originating export with independent trusted output."""

import json
import os
import resource
import signal
import sys
from threading import Event, Thread
from time import monotonic

from task_operations import ROOT, TASK, encoded, keep, ref


SECONDS = 300
MEMORY = 8 << 30
ORIGIN = {
    'path': 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work/G6-GEOMETRY-B/native-geometry-b-r2-RestProjectorTensor-export/execution.json',
    'sha256': '03330a8d61fe224cb6cbbb1d485dd32957027950628507759e44718cff51ce03',
}
MODULE = 'AEtherFlow.GRBenchmark.RestProjectorTensor'
TARGETS = [MODULE + '.' + name for name in ('covariant_apply', 'mixed_apply', 'lower_mixed',
                                            'raise_first', 'mixed_components', 'covariant_contract', 'mixed_comp')]


def compare(trusted):
    started = monotonic()
    done = Event()
    details = {'originating_export': ORIGIN, 'trusted_export': trusted, 'task': ref(TASK),
               'limits': {'seconds': SECONDS, 'memory_bytes': MEMORY, 'diagnostic_bytes': 65536, 'raw_line_bytes': 8 << 20}}

    def peak():
        value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        return value if sys.platform == 'darwin' else value * 1024

    def stopped(number, _frame):
        raise RuntimeError({signal.SIGALRM: 'wall_limit_300_seconds', signal.SIGUSR1: 'rss_limit_8_GiB',
                            signal.SIGTERM: 'stopped_by_owner', signal.SIGINT: 'interrupted'}[number])

    def monitor():
        while not done.wait(0.1):
            if peak() > MEMORY:
                os.kill(os.getpid(), signal.SIGUSR1)
                return

    for number in (signal.SIGALRM, signal.SIGUSR1, signal.SIGTERM, signal.SIGINT):
        signal.signal(number, stopped)
    signal.setitimer(signal.ITIMER_REAL, max(0.001, started + SECONDS - monotonic()))
    watcher = Thread(target=monitor, daemon=True)
    watcher.start()
    try:
        sys.path.insert(0, str(ROOT / 'tools/physics'))
        import formal_check as formal
        from source_records import RecordError

        assert formal.RAW_LINE_BYTES == details['limits']['raw_line_bytes']
        original, original_header, actual = formal._raw_export(ORIGIN)
        carrier, trusted_header, expected = formal._raw_export(trusted)
        assert original['output']['sha256'] == 'a59dd8037f1d0b107a9b53ee955b719553bc95e2457da5944fdd39f1eebd8a8a'
        assert original['profile'] == carrier['profile'] and original_header['selected'] == TARGETS
        assert original_header['module'] == trusted_header['module'] == MODULE
        a_owned, e_owned = set(original_header['owned_declarations']), set(trusted_header['owned_declarations'])
        a_names, e_names = set(actual), set(expected)
        absent_imports = sorted(a_names - e_names - a_owned)
        changed_types = [name for name in TARGETS if name not in expected or
                         (actual[name]['type'], actual[name]['universes']) != (expected[name]['type'], expected[name]['universes'])]
        details.update({'originating_rows': len(actual), 'trusted_rows': len(expected), 'originating_owned': len(a_owned),
                        'trusted_owned': len(e_owned), 'trusted_only_owned': sorted(e_owned - a_owned),
                        'candidate_imports_absent_count': len(absent_imports), 'candidate_imports_absent': absent_imports[:100],
                        'changed_target_types': changed_types})
        try:
            formal._compare_environment(original_header, actual, trusted_header, expected, set(TARGETS))
        except RecordError as error:
            details.update(status='structural_comparison_refused', diagnostic=str(error))
        else:
            details.update(status='structural_environment_matches_original_candidate')
    except (RuntimeError, AssertionError, OSError, ValueError) as error:
        details.update(status='structural_comparison_stopped', diagnostic=str(error))
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        done.set()
        watcher.join(timeout=1)
    elapsed, observed_peak = monotonic() - started, peak()
    if elapsed > SECONDS or observed_peak > MEMORY:
        details.update(status='structural_comparison_stopped', diagnostic='comparison exceeded the selected wall or RSS bound')
    details.update(elapsed_seconds=round(elapsed, 6), peak_rss_bytes=observed_peak)
    assert len(encoded(details)) <= details['limits']['diagnostic_bytes']
    label = 'geometry-G05T-original-versus-trusted-' + trusted['sha256'] + '.json'
    return keep(label, encoded(details))


if __name__ == '__main__':
    print(json.dumps(compare(json.load(sys.stdin))), flush=True)
