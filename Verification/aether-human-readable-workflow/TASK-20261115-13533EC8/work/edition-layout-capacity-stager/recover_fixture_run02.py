"""Reconcile the exact previously interrupted isolated run02 transaction."""

from pathlib import Path
import sys

WORK = Path(__file__).resolve().parent
sys.path.insert(0, str(WORK))
import fixture_tools as ft

root = WORK / 'isolated-owner-run02'
operation = 'TXN-7e4aa16d625e4e918153415cbfe6b280'
ft.require(root == Path.cwd(), 'Recovery must run in the original bounded owner root.')
owner = ft.load_provider(root / ft.SCRIPTS / 'task_state.py', 'isolated_layout_run02_recovery')
driver = ft.Driver(root, owner)
intent_path = driver.tasks / '.tmp' / (operation + '.json')
intent, text = owner.read_transaction_intent(intent_path, driver.tasks)
raw = text.encode()
post = owner.task_json_text(intent['planned_state'], driver.folder).encode()
ft.require(ft.digest(raw) == '134615b4e6ef1cab0357a8116535019306a33a94208b12802e1718c81cb2b172'
           and len(raw) == 10_488_409 and len(post) == 10_146_757
           and intent['expected_revision'] == driver.state['revision'] == 1238
           and intent['pre_state_sha256'] == ft.digest(driver.text.encode())
           and intent['post_state_sha256'] == ft.digest(post)
           and intent['operation_id'] == operation
           and all(intent[key] == value for key, value in ft.AUTH.items()),
           'The same staged owner did not reopen the exact pending operation.')
frozen = ft.save(root, '_fixture_evidence/combined-interrupted-intent.json', raw)
registered = intent['artifacts']
ft.require(len(registered) == 1, 'The exact partial file set changed.')
artifact = ft.ref(root, (driver.folder / registered[0]['path']).relative_to(root).as_posix())
response = ft.ref(root, (driver.folder / intent['response_path']).relative_to(root).as_posix())
ft.require(artifact['sha256'] == registered[0]['sha256'] and response['sha256'] == intent['response_sha256'],
           'The already published partial files differ.')
result = owner.reconcile_transaction(root, driver.tasks, ft.TASK_ID, 1238, operation, actor_payload=ft.AUTH)
repeat = owner.reconcile_transaction(root, driver.tasks, ft.TASK_ID, 1238, operation, actor_payload=ft.AUTH)
reader = ft.Driver(root, owner)
ft.require(result['status'] == 'transaction_reconciled' and result['revision_after'] == 1239
           and repeat['status'] == 'already_reconciled' and not intent_path.exists()
           and reader.text.encode() == post,
           'Owner recovery did not produce the exact frozen state.')
receipt_path = Path(result['reconciliation_receipt']).relative_to(root).as_posix()
report = {'status': result['status'], 'retry': repeat['status'], 'operation': operation,
          'root': str(root), 'intent': frozen, 'response': response, 'artifact': artifact,
          'state_bytes': len(post), 'intent_bytes': len(raw), 'overhead': len(raw)-len(post),
          'reconciliation_receipt': ft.ref(root, receipt_path), 'recovered_task': ft.ref(root, ft.TASK_PATH)}
raw_report = ft.encode(report)
ft.save(root, '_fixture_evidence/run02-recovery.json', raw_report)
sys.stdout.buffer.write(raw_report)
