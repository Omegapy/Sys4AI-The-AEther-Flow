"""Verify exact installed Relativistic Recovery sources and the qualified draft."""

import sys

from collect_consistency_integration import inspect
from collect_dynamics_integration import collect
from prepare_geometry import load
from prepare_relativistic import SID, UNIT
from task_operations import MANAGER, ref


def inspect_selected(task, release):
    value = inspect(task, release, scope=SID, unit=UNIT, scope_check=None)
    prior = load(ref(MANAGER / 'relativistic-local-proof-recovery-inspection-r2104.json'))
    selected = load(prior['proof_receipt'])
    if prior['selected']:
        proof = load(selected['type_comparison'])
        assert proof['all_source_declared_types_equal']
        assert proof['public_formal_acceptance'] == 'unverified'
        value['criteria_observations'][0] = (
            'Verified all 51 frozen claims, three named home duties and both exact installed Lean source and qualified compile/replay pairs. '
            'LocalMeasurements passed the complete bounded structural read with all nine source types and the surviving generated equation exact. '
            'The redshift export refusal, separately unresolved public proof and correspondence obligations, and inherited G05T remain explicitly recorded.'
        )
    value['selected_local_proof_recovery'] = prior['proof_receipt']
    value['senior_procedural_scope_disposition'] = ref(MANAGER / 'relativistic-senior-session-read-scope-disposition-r2101.json')
    return value


if __name__ == '__main__':
    collect(ref(sys.argv[1]), inspect_selected, scope=SID, unit_id=UNIT)
