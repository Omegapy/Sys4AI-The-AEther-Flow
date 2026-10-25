"""Supported status-only tracking; preserves all approved plan definitions."""
from track_progress import call, progress, PLAN

reason = ('Selected Task reader maintenance requires current records/native/delivery '
          'dependency evidence; original source work and accepted proposal remain retained.')

def current(task_id):
    value = call(['show', PLAN])
    return next(t for t in value['data']['canonical']['tasks'] if t['task_id'] == task_id)

if current('TASK-009')['status'] == 'in_progress':
    progress('update-task', 'TASK-009', {'patch':{'status':'blocked', 'blocker_reason':reason},
        'summary':'Hold the original projector implementation on affected current owner dependencies.'})
for task_id in ('TASK-011', 'TASK-010', 'TASK-008', 'TASK-007', 'TASK-005'):
    task = current(task_id)
    if task['status'] == 'completed':
        progress('update-task', task_id, {'patch':{'status':'in_progress'}, 'confirmed':True,
            'summary':'Reopen only tracking applicability before the necessary dependency refresh; preserve all original evidence.'})
    if current(task_id)['status'] == 'in_progress':
        progress('update-task', task_id, {'patch':{'status':'blocked', 'blocker_reason':reason},
            'summary':'Wait for current prerequisite verification without changing approved criteria or source scope.'})
if current('TASK-004')['status'] == 'completed':
    progress('update-task', 'TASK-004', {'patch':{'status':'in_progress'}, 'confirmed':True,
        'summary':'The same records owner is admitted for the exact reviewed reader successor and original six criteria.'})
