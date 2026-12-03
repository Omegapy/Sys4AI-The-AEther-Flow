"""Read-only adapter to the actual installed Task owner, without schema extension."""
from __future__ import annotations
import importlib.util
import builtins
import types
import json
from collections import OrderedDict
from contextlib import contextmanager
from contextvars import ContextVar
from functools import wraps
from pathlib import Path
from threading import Lock
from collaboration_store import CollaborationError, digest, exact, identifier, parts, read_bytes, reference, require

_TASK_MODULES = {}
_TASK_LOCK = Lock()
# Exact reviewed read-owner profile. Unknown/custom editions are never imported.
OWNER_PROFILES = {'current': {'files': {'.agents/skills/agent-task/scripts/task_state.py': '522060270f34ad90a74ec7897b750f2577212ddf16747d3c02a94b20e17c0091',
                       '.agents/skills/agent-task/scripts/orchestration_state.py': 'fee4cb359bd1598888769ac95687128eb010936b9be722168e5cac73bfe100f6',
                       '.agents/skills/agent-task/scripts/native_observations.py': 'cc3bf1eaad4ac248c44c84da356d35a9a8186a181d214ff3fb15ed0ca0436e31',
                       '.agents/skills/manage-subagent-roles/scripts/role_catalog.py': 'b649dc368d9b4f2d8eec032aaf2ae28e08ff493bbaf07d20ef21a55a52fd0cb2',
                       '.agents/skills/agent-task/assets/task-capacity-exceptions.json': 'a6257cbfe05fc80a53de2c05566e22c9b77c57b41c8051a0cfd3ba7296f3c967',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json': 'a70d387e2159c19a5bb076d0642089f3b1fed8a6edf78d4c6b40af48bf4d7251',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8.json': '674793dc24c28f72502407d89dbda95b500bef207eef2f3042db75a90231f278',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-successor.json': '389859a645da869d5808c148e8f3a6fe870db39bfff48c0653614f07155705a6',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-analytical.json': 'c5e339e1f2df0d2d7ee6d0d66e5be1eae12fbfb3179ade04e8f154ba8d07b50d',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family.json': '82362bbd4904d1fc0c6e81092c01160d7171c267ff789639f978626c5745db5c',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-final.json': '97b356367ebccb3be13cd569758de12d6a2eeaa675320d1bbc3fc982ee3fd075',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-closeout.json': 'c90a785d5dab8592971770f115fa6cc012c8b7c5cda274eaea8c72094c2dc6dc',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-settings-g3.json': '191ef08b6148d8a8bf8a3220b9fadec12f701819d83fa37ffe19a742f44af5a5',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-delivery.json': '565112d30f35da51f917e663a56285443812b79fcf8469397461437eba008440',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-correction-g3.json': '7f7ac4993158b6a31703f8034f560d52d6f8a860f2d2fc13c152c19f50d13b0e',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-followup-g3.json': '2b944ceb2404d2250e3321cbc831d22622ee3e6fb96efe817c2ac8996c895876',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-sequence-attribution-g3.json': '42f0743b2635631b2c120eb0ac694928eef7c8deee2b7e64b8db976830f3c81d',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-r5-findings-g3.json': '98eb3ebb6ee2365ed2680991687c3024735f706daaa4a2f8aae51a911ff15c93',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-page-break-g3.json': '07dd6f140b98c757ee8ee834bf30ab4fd780dc7e4555ad1b86e97da2708e8bb8',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-six-science-g3.json': '56d5ea81fef50f72457ff832566e67d975c29a26e3879ca638ed3200a7f38092',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-seven-science-g3.json': '8ccb7e3db9eddf9ea419a1b0c10f69a0a85cf54fec830de91f42bc206547aa9b',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-eight-science-g3.json': 'c2fa990673d40b801d5c1211ec798c004d65c4d6a1189f7bed330045a36bb837',
                       '.agents/skills/agent-task/assets/task-capacity-TASK-20261127-D1F10068.json': '25d5d9ebe70d425b164ed171644973c5da90faee39c974f72b3dd95de4bceebd',
                       '.agents/skills/agent-task/scripts/publication_evidence.py': 'b59c8072e519c33b4327f34f50158786434462b3b5f198ba8e818d6567c1b91c'},
             'versions': [1, 2]},
 'depot-v1': {'files': {'.agents/skills/agent-task/scripts/task_state.py': 'b53bca05601b742b28bd9d8f87c4dcee0bb22500f210b21666a508e45440d604',
                        '.agents/skills/agent-task/scripts/orchestration_state.py': '9e2ad68ec90980c736ec5fc6bb1396aff0ea98e90918a20f3adc75b685546368',
                        '.agents/skills/manage-subagent-roles/scripts/role_catalog.py': 'b649dc368d9b4f2d8eec032aaf2ae28e08ff493bbaf07d20ef21a55a52fd0cb2'},
              'versions': [1]},
 'current-goal': {'files': {'.agents/skills/agent-task/scripts/task_state.py': '3e2d27bdd89c0537b50ba4ff6a98887cde6a46d559e2e31ab119e05b255966d2',
                            '.agents/skills/agent-task/scripts/orchestration_state.py': 'fee4cb359bd1598888769ac95687128eb010936b9be722168e5cac73bfe100f6',
                            '.agents/skills/agent-task/scripts/native_observations.py': 'cc3bf1eaad4ac248c44c84da356d35a9a8186a181d214ff3fb15ed0ca0436e31',
                            '.agents/skills/manage-subagent-roles/scripts/role_catalog.py': '9151693c83e7a9de4b51054a9c34acd33d122f968df83fe40c5be082264ad4cf',
                            '.agents/skills/agent-task/assets/task-capacity-exceptions.json': 'a6257cbfe05fc80a53de2c05566e22c9b77c57b41c8051a0cfd3ba7296f3c967',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json': 'a70d387e2159c19a5bb076d0642089f3b1fed8a6edf78d4c6b40af48bf4d7251',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8.json': '674793dc24c28f72502407d89dbda95b500bef207eef2f3042db75a90231f278',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-successor.json': '389859a645da869d5808c148e8f3a6fe870db39bfff48c0653614f07155705a6',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-analytical.json': 'c5e339e1f2df0d2d7ee6d0d66e5be1eae12fbfb3179ade04e8f154ba8d07b50d',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family.json': '82362bbd4904d1fc0c6e81092c01160d7171c267ff789639f978626c5745db5c',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-final.json': '97b356367ebccb3be13cd569758de12d6a2eeaa675320d1bbc3fc982ee3fd075',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-closeout.json': 'c90a785d5dab8592971770f115fa6cc012c8b7c5cda274eaea8c72094c2dc6dc',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-settings-g3.json': '191ef08b6148d8a8bf8a3220b9fadec12f701819d83fa37ffe19a742f44af5a5',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-delivery.json': '565112d30f35da51f917e663a56285443812b79fcf8469397461437eba008440',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-correction-g3.json': '7f7ac4993158b6a31703f8034f560d52d6f8a860f2d2fc13c152c19f50d13b0e',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-followup-g3.json': '2b944ceb2404d2250e3321cbc831d22622ee3e6fb96efe817c2ac8996c895876',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-sequence-attribution-g3.json': '42f0743b2635631b2c120eb0ac694928eef7c8deee2b7e64b8db976830f3c81d',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-r5-findings-g3.json': '98eb3ebb6ee2365ed2680991687c3024735f706daaa4a2f8aae51a911ff15c93',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-page-break-g3.json': '07dd6f140b98c757ee8ee834bf30ab4fd780dc7e4555ad1b86e97da2708e8bb8',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-six-science-g3.json': '56d5ea81fef50f72457ff832566e67d975c29a26e3879ca638ed3200a7f38092',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-seven-science-g3.json': '8ccb7e3db9eddf9ea419a1b0c10f69a0a85cf54fec830de91f42bc206547aa9b',
                            '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-eight-science-g3.json': 'c2fa990673d40b801d5c1211ec798c004d65c4d6a1189f7bed330045a36bb837',
                            '.agents/skills/agent-task/scripts/publication_evidence.py': 'b59c8072e519c33b4327f34f50158786434462b3b5f198ba8e818d6567c1b91c',
                            '.agents/skills/agent-task/scripts/goal_owner_bridge.py': '10907902924d96a43173c8aaa85d7ec61457c6662dd45b8ec7cc1f437b874c23'},
                  'versions': [1, 2]},
 'current-goal-capacity': {'files': {'.agents/skills/agent-task/scripts/task_state.py': '3d034ba6bfd716aa1b310570127f15a3e3db6ce164d422429392a52639858700',
                                     '.agents/skills/agent-task/scripts/orchestration_state.py': 'fee4cb359bd1598888769ac95687128eb010936b9be722168e5cac73bfe100f6',
                                     '.agents/skills/agent-task/scripts/native_observations.py': 'cc3bf1eaad4ac248c44c84da356d35a9a8186a181d214ff3fb15ed0ca0436e31',
                                     '.agents/skills/manage-subagent-roles/scripts/role_catalog.py': '9151693c83e7a9de4b51054a9c34acd33d122f968df83fe40c5be082264ad4cf',
                                     '.agents/skills/agent-task/assets/task-capacity-exceptions.json': 'a6257cbfe05fc80a53de2c05566e22c9b77c57b41c8051a0cfd3ba7296f3c967',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json': 'a70d387e2159c19a5bb076d0642089f3b1fed8a6edf78d4c6b40af48bf4d7251',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8.json': '674793dc24c28f72502407d89dbda95b500bef207eef2f3042db75a90231f278',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-successor.json': '389859a645da869d5808c148e8f3a6fe870db39bfff48c0653614f07155705a6',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-analytical.json': 'c5e339e1f2df0d2d7ee6d0d66e5be1eae12fbfb3179ade04e8f154ba8d07b50d',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family.json': '82362bbd4904d1fc0c6e81092c01160d7171c267ff789639f978626c5745db5c',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-final.json': '97b356367ebccb3be13cd569758de12d6a2eeaa675320d1bbc3fc982ee3fd075',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-closeout.json': 'c90a785d5dab8592971770f115fa6cc012c8b7c5cda274eaea8c72094c2dc6dc',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-settings-g3.json': '191ef08b6148d8a8bf8a3220b9fadec12f701819d83fa37ffe19a742f44af5a5',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-delivery.json': '565112d30f35da51f917e663a56285443812b79fcf8469397461437eba008440',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-correction-g3.json': '7f7ac4993158b6a31703f8034f560d52d6f8a860f2d2fc13c152c19f50d13b0e',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-followup-g3.json': '2b944ceb2404d2250e3321cbc831d22622ee3e6fb96efe817c2ac8996c895876',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-sequence-attribution-g3.json': '42f0743b2635631b2c120eb0ac694928eef7c8deee2b7e64b8db976830f3c81d',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-r5-findings-g3.json': '98eb3ebb6ee2365ed2680991687c3024735f706daaa4a2f8aae51a911ff15c93',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-page-break-g3.json': '07dd6f140b98c757ee8ee834bf30ab4fd780dc7e4555ad1b86e97da2708e8bb8',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-six-science-g3.json': '56d5ea81fef50f72457ff832566e67d975c29a26e3879ca638ed3200a7f38092',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-seven-science-g3.json': '8ccb7e3db9eddf9ea419a1b0c10f69a0a85cf54fec830de91f42bc206547aa9b',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-eight-science-g3.json': 'c2fa990673d40b801d5c1211ec798c004d65c4d6a1189f7bed330045a36bb837',
                                     '.agents/skills/agent-task/scripts/publication_evidence.py': 'b59c8072e519c33b4327f34f50158786434462b3b5f198ba8e818d6567c1b91c',
                                     '.agents/skills/agent-task/scripts/goal_owner_bridge.py': '10907902924d96a43173c8aaa85d7ec61457c6662dd45b8ec7cc1f437b874c23',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261127-D1F10068.json': '25d5d9ebe70d425b164ed171644973c5da90faee39c974f72b3dd95de4bceebd'},
                           'versions': [1, 2]},
 'current-goal-capacity-manager': {'files': {'.agents/skills/agent-task/scripts/task_state.py': '3d034ba6bfd716aa1b310570127f15a3e3db6ce164d422429392a52639858700',
                                     '.agents/skills/agent-task/scripts/orchestration_state.py': '918d7d7f41fb6b60429d29533a8d6c9519f6dfde94259e174b647e306f449ba7',
                                     '.agents/skills/agent-task/scripts/native_observations.py': 'cc3bf1eaad4ac248c44c84da356d35a9a8186a181d214ff3fb15ed0ca0436e31',
                                     '.agents/skills/manage-subagent-roles/scripts/role_catalog.py': '9151693c83e7a9de4b51054a9c34acd33d122f968df83fe40c5be082264ad4cf',
                                     '.agents/skills/agent-task/assets/task-capacity-exceptions.json': 'a6257cbfe05fc80a53de2c05566e22c9b77c57b41c8051a0cfd3ba7296f3c967',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json': 'a70d387e2159c19a5bb076d0642089f3b1fed8a6edf78d4c6b40af48bf4d7251',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8.json': '674793dc24c28f72502407d89dbda95b500bef207eef2f3042db75a90231f278',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-successor.json': '389859a645da869d5808c148e8f3a6fe870db39bfff48c0653614f07155705a6',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-analytical.json': 'c5e339e1f2df0d2d7ee6d0d66e5be1eae12fbfb3179ade04e8f154ba8d07b50d',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family.json': '82362bbd4904d1fc0c6e81092c01160d7171c267ff789639f978626c5745db5c',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-final.json': '97b356367ebccb3be13cd569758de12d6a2eeaa675320d1bbc3fc982ee3fd075',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-closeout.json': 'c90a785d5dab8592971770f115fa6cc012c8b7c5cda274eaea8c72094c2dc6dc',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-settings-g3.json': '191ef08b6148d8a8bf8a3220b9fadec12f701819d83fa37ffe19a742f44af5a5',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-delivery.json': '565112d30f35da51f917e663a56285443812b79fcf8469397461437eba008440',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-correction-g3.json': '7f7ac4993158b6a31703f8034f560d52d6f8a860f2d2fc13c152c19f50d13b0e',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-followup-g3.json': '2b944ceb2404d2250e3321cbc831d22622ee3e6fb96efe817c2ac8996c895876',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-sequence-attribution-g3.json': '42f0743b2635631b2c120eb0ac694928eef7c8deee2b7e64b8db976830f3c81d',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-r5-findings-g3.json': '98eb3ebb6ee2365ed2680991687c3024735f706daaa4a2f8aae51a911ff15c93',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-page-break-g3.json': '07dd6f140b98c757ee8ee834bf30ab4fd780dc7e4555ad1b86e97da2708e8bb8',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-six-science-g3.json': '56d5ea81fef50f72457ff832566e67d975c29a26e3879ca638ed3200a7f38092',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-seven-science-g3.json': '8ccb7e3db9eddf9ea419a1b0c10f69a0a85cf54fec830de91f42bc206547aa9b',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-eight-science-g3.json': 'c2fa990673d40b801d5c1211ec798c004d65c4d6a1189f7bed330045a36bb837',
                                     '.agents/skills/agent-task/scripts/publication_evidence.py': 'b59c8072e519c33b4327f34f50158786434462b3b5f198ba8e818d6567c1b91c',
                                     '.agents/skills/agent-task/scripts/goal_owner_bridge.py': '10907902924d96a43173c8aaa85d7ec61457c6662dd45b8ec7cc1f437b874c23',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261127-D1F10068.json': '25d5d9ebe70d425b164ed171644973c5da90faee39c974f72b3dd95de4bceebd'},
                           'versions': [1, 2]},
 'current-vacuum-clock-capacity': {'files': {'.agents/skills/agent-task/scripts/task_state.py': 'f64a6edbd57a10ea8b7036e16e2adf26711187113909c87cab3eef1da407d38c',
                                     '.agents/skills/agent-task/scripts/orchestration_state.py': '918d7d7f41fb6b60429d29533a8d6c9519f6dfde94259e174b647e306f449ba7',
                                     '.agents/skills/agent-task/scripts/native_observations.py': 'cc3bf1eaad4ac248c44c84da356d35a9a8186a181d214ff3fb15ed0ca0436e31',
                                     '.agents/skills/manage-subagent-roles/scripts/role_catalog.py': '9151693c83e7a9de4b51054a9c34acd33d122f968df83fe40c5be082264ad4cf',
                                     '.agents/skills/agent-task/assets/task-capacity-exceptions.json': 'a6257cbfe05fc80a53de2c05566e22c9b77c57b41c8051a0cfd3ba7296f3c967',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json': 'a70d387e2159c19a5bb076d0642089f3b1fed8a6edf78d4c6b40af48bf4d7251',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8.json': '674793dc24c28f72502407d89dbda95b500bef207eef2f3042db75a90231f278',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-successor.json': '389859a645da869d5808c148e8f3a6fe870db39bfff48c0653614f07155705a6',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-analytical.json': 'c5e339e1f2df0d2d7ee6d0d66e5be1eae12fbfb3179ade04e8f154ba8d07b50d',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family.json': '82362bbd4904d1fc0c6e81092c01160d7171c267ff789639f978626c5745db5c',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-final.json': '97b356367ebccb3be13cd569758de12d6a2eeaa675320d1bbc3fc982ee3fd075',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-closeout.json': 'c90a785d5dab8592971770f115fa6cc012c8b7c5cda274eaea8c72094c2dc6dc',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-settings-g3.json': '191ef08b6148d8a8bf8a3220b9fadec12f701819d83fa37ffe19a742f44af5a5',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-delivery.json': '565112d30f35da51f917e663a56285443812b79fcf8469397461437eba008440',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-correction-g3.json': '7f7ac4993158b6a31703f8034f560d52d6f8a860f2d2fc13c152c19f50d13b0e',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-followup-g3.json': '2b944ceb2404d2250e3321cbc831d22622ee3e6fb96efe817c2ac8996c895876',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-sequence-attribution-g3.json': '42f0743b2635631b2c120eb0ac694928eef7c8deee2b7e64b8db976830f3c81d',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-r5-findings-g3.json': '98eb3ebb6ee2365ed2680991687c3024735f706daaa4a2f8aae51a911ff15c93',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-page-break-g3.json': '07dd6f140b98c757ee8ee834bf30ab4fd780dc7e4555ad1b86e97da2708e8bb8',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-six-science-g3.json': '56d5ea81fef50f72457ff832566e67d975c29a26e3879ca638ed3200a7f38092',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-seven-science-g3.json': '8ccb7e3db9eddf9ea419a1b0c10f69a0a85cf54fec830de91f42bc206547aa9b',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-eight-science-g3.json': 'c2fa990673d40b801d5c1211ec798c004d65c4d6a1189f7bed330045a36bb837',
                                     '.agents/skills/agent-task/scripts/publication_evidence.py': 'b59c8072e519c33b4327f34f50158786434462b3b5f198ba8e818d6567c1b91c',
                                     '.agents/skills/agent-task/scripts/goal_owner_bridge.py': '10907902924d96a43173c8aaa85d7ec61457c6662dd45b8ec7cc1f437b874c23',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261127-D1F10068.json': '25d5d9ebe70d425b164ed171644973c5da90faee39c974f72b3dd95de4bceebd',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261201-17166D9E.json': '5d7dcd03aa6637305b4fc857f6f9b0cb095667312fec2ec58f16fa6e60a16753'},
                           'versions': [1, 2]},
 'current-publication-read-v2': {'files': {'.agents/skills/agent-task/scripts/task_state.py': '40a5ad8bf2e8f77488efa04884105ff95a8a77ecb640fbd773d1e8da416c72fb',
                                     '.agents/skills/agent-task/scripts/orchestration_state.py': '918d7d7f41fb6b60429d29533a8d6c9519f6dfde94259e174b647e306f449ba7',
                                     '.agents/skills/agent-task/scripts/native_observations.py': 'cc3bf1eaad4ac248c44c84da356d35a9a8186a181d214ff3fb15ed0ca0436e31',
                                     '.agents/skills/manage-subagent-roles/scripts/role_catalog.py': '9151693c83e7a9de4b51054a9c34acd33d122f968df83fe40c5be082264ad4cf',
                                     '.agents/skills/agent-task/assets/task-capacity-exceptions.json': 'a6257cbfe05fc80a53de2c05566e22c9b77c57b41c8051a0cfd3ba7296f3c967',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json': 'a70d387e2159c19a5bb076d0642089f3b1fed8a6edf78d4c6b40af48bf4d7251',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8.json': '674793dc24c28f72502407d89dbda95b500bef207eef2f3042db75a90231f278',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-successor.json': '389859a645da869d5808c148e8f3a6fe870db39bfff48c0653614f07155705a6',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-analytical.json': 'c5e339e1f2df0d2d7ee6d0d66e5be1eae12fbfb3179ade04e8f154ba8d07b50d',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family.json': '82362bbd4904d1fc0c6e81092c01160d7171c267ff789639f978626c5745db5c',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-final.json': '97b356367ebccb3be13cd569758de12d6a2eeaa675320d1bbc3fc982ee3fd075',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-closeout.json': 'c90a785d5dab8592971770f115fa6cc012c8b7c5cda274eaea8c72094c2dc6dc',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-settings-g3.json': '191ef08b6148d8a8bf8a3220b9fadec12f701819d83fa37ffe19a742f44af5a5',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-delivery.json': '565112d30f35da51f917e663a56285443812b79fcf8469397461437eba008440',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-correction-g3.json': '7f7ac4993158b6a31703f8034f560d52d6f8a860f2d2fc13c152c19f50d13b0e',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-followup-g3.json': '2b944ceb2404d2250e3321cbc831d22622ee3e6fb96efe817c2ac8996c895876',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-sequence-attribution-g3.json': '42f0743b2635631b2c120eb0ac694928eef7c8deee2b7e64b8db976830f3c81d',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-r5-findings-g3.json': '98eb3ebb6ee2365ed2680991687c3024735f706daaa4a2f8aae51a911ff15c93',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-page-break-g3.json': '07dd6f140b98c757ee8ee834bf30ab4fd780dc7e4555ad1b86e97da2708e8bb8',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-six-science-g3.json': '56d5ea81fef50f72457ff832566e67d975c29a26e3879ca638ed3200a7f38092',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-seven-science-g3.json': '8ccb7e3db9eddf9ea419a1b0c10f69a0a85cf54fec830de91f42bc206547aa9b',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-eight-science-g3.json': 'c2fa990673d40b801d5c1211ec798c004d65c4d6a1189f7bed330045a36bb837',
                                     '.agents/skills/agent-task/scripts/publication_evidence.py': 'b59c8072e519c33b4327f34f50158786434462b3b5f198ba8e818d6567c1b91c',
                                     '.agents/skills/agent-task/scripts/goal_owner_bridge.py': '10907902924d96a43173c8aaa85d7ec61457c6662dd45b8ec7cc1f437b874c23',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261127-D1F10068.json': '25d5d9ebe70d425b164ed171644973c5da90faee39c974f72b3dd95de4bceebd',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261201-17166D9E.json': '5d7dcd03aa6637305b4fc857f6f9b0cb095667312fec2ec58f16fa6e60a16753'},
                           'versions': [1, 2]},
 'current-approved-research-pdf-v1': {'files': {'.agents/skills/agent-task/scripts/task_state.py': '40a5ad8bf2e8f77488efa04884105ff95a8a77ecb640fbd773d1e8da416c72fb',
                                     '.agents/skills/agent-task/scripts/orchestration_state.py': '55aebe2404eea2d7de89251c6ac25677addbd6d5d2c3675bb3b1af4d1c6f13bc',
                                     '.agents/skills/agent-task/scripts/native_observations.py': 'cc3bf1eaad4ac248c44c84da356d35a9a8186a181d214ff3fb15ed0ca0436e31',
                                     '.agents/skills/manage-subagent-roles/scripts/role_catalog.py': '9151693c83e7a9de4b51054a9c34acd33d122f968df83fe40c5be082264ad4cf',
                                     '.agents/skills/agent-task/assets/task-capacity-exceptions.json': 'a6257cbfe05fc80a53de2c05566e22c9b77c57b41c8051a0cfd3ba7296f3c967',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json': 'a70d387e2159c19a5bb076d0642089f3b1fed8a6edf78d4c6b40af48bf4d7251',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8.json': '674793dc24c28f72502407d89dbda95b500bef207eef2f3042db75a90231f278',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-successor.json': '389859a645da869d5808c148e8f3a6fe870db39bfff48c0653614f07155705a6',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-analytical.json': 'c5e339e1f2df0d2d7ee6d0d66e5be1eae12fbfb3179ade04e8f154ba8d07b50d',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family.json': '82362bbd4904d1fc0c6e81092c01160d7171c267ff789639f978626c5745db5c',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-final.json': '97b356367ebccb3be13cd569758de12d6a2eeaa675320d1bbc3fc982ee3fd075',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-closeout.json': 'c90a785d5dab8592971770f115fa6cc012c8b7c5cda274eaea8c72094c2dc6dc',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-settings-g3.json': '191ef08b6148d8a8bf8a3220b9fadec12f701819d83fa37ffe19a742f44af5a5',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-delivery.json': '565112d30f35da51f917e663a56285443812b79fcf8469397461437eba008440',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-correction-g3.json': '7f7ac4993158b6a31703f8034f560d52d6f8a860f2d2fc13c152c19f50d13b0e',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-family-followup-g3.json': '2b944ceb2404d2250e3321cbc831d22622ee3e6fb96efe817c2ac8996c895876',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-sequence-attribution-g3.json': '42f0743b2635631b2c120eb0ac694928eef7c8deee2b7e64b8db976830f3c81d',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-r5-findings-g3.json': '98eb3ebb6ee2365ed2680991687c3024735f706daaa4a2f8aae51a911ff15c93',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-layout-page-break-g3.json': '07dd6f140b98c757ee8ee834bf30ab4fd780dc7e4555ad1b86e97da2708e8bb8',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-six-science-g3.json': '56d5ea81fef50f72457ff832566e67d975c29a26e3879ca638ed3200a7f38092',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-seven-science-g3.json': '8ccb7e3db9eddf9ea419a1b0c10f69a0a85cf54fec830de91f42bc206547aa9b',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-round-eight-science-g3.json': 'c2fa990673d40b801d5c1211ec798c004d65c4d6a1189f7bed330045a36bb837',
                                     '.agents/skills/agent-task/scripts/publication_evidence.py': '45c025be60e44ca379983797c558cadcfdbfeb1dedb274f1d9fd8175f34d0999',
                                     '.agents/skills/agent-task/scripts/goal_owner_bridge.py': '10907902924d96a43173c8aaa85d7ec61457c6662dd45b8ec7cc1f437b874c23',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261127-D1F10068.json': '25d5d9ebe70d425b164ed171644973c5da90faee39c974f72b3dd95de4bceebd',
                                     '.agents/skills/agent-task/assets/task-capacity-TASK-20261201-17166D9E.json': '5d7dcd03aa6637305b4fc857f6f9b0cb095667312fec2ec58f16fa6e60a16753'},
                           'versions': [1, 2]}}
OWNER_PROFILE = OWNER_PROFILES['current']['files']
CURRENT_OWNER_PROFILES = frozenset({'current', 'current-goal', 'current-goal-capacity', 'current-goal-capacity-manager',
                                    'current-vacuum-clock-capacity', 'current-publication-read-v2',
                                    'current-approved-research-pdf-v1'})


def provider_profile(root):
    """Exact whole reviewed provider edition; never compose pins across profiles."""
    for name, profile in OWNER_PROFILES.items():
        try:
            buffers = {str(Path(root) / raw): read_bytes(root, raw) for raw in profile['files']}
            if all(digest(buffers[str(Path(root) / raw)]) == expected for raw, expected in profile['files'].items()):
                return name, buffers
        except (CollaborationError, OSError):
            continue
    raise CollaborationError('COLLAB_OWNER_UNSUPPORTED')


def provider_buffers(root):
    return provider_profile(root)[1]


class _CurrentOrchestrationRead:
    """Bind the installed owner's selected predecessor to one current read."""

    def __init__(self, owner, root):
        self._owner = owner
        self._root = Path(root).absolute()
        self._completed_verification = ContextVar('collaboration_completed_edition_read', default=None)

    def __getattr__(self, name):
        return getattr(self._owner.orch, name)

    def _retained_source(self, task, folder):
        try:
            return self._owner.retained_task_verifications(task, folder)
        except self._owner.TaskError as exc:
            raise self._owner.orch.OrchestrationError(exc.code, exc.message) from exc

    @contextmanager
    def edition_read_admissions(self, task, root, folder):
        """Keep the same checked predecessor for one completed publication read."""
        orch = self._owner.orch
        with orch.edition_read_admissions(task, root, folder):
            if (self._completed_verification.get() is task or root != self._root
                    or not orch._edition_selected(task, task['orchestration'], root, folder)
                    or task['status'] != 'completed' or task['orchestration']['stage'] != 'finished'):
                yield
                return
            selected = self._retained_source(task, folder)
            token = self._completed_verification.set(task)
            try:
                with orch.using_retained_verifications(selected):
                    yield
            finally:
                self._completed_verification.reset(token)

    def versioned(self, function):
        owner = self._owner
        retained_folders = (owner.MIGRATION_CAPACITY_TASK_FOLDER, owner.EDITION_CAPACITY_TASK_FOLDER)

        @wraps(function)
        def read(task, *args, **kwargs):
            if (self._completed_verification.get() is task or task.get('schema_version') != 2
                    or task.get('folder_name') not in retained_folders):
                return function(task, *args, **kwargs)
            folder = self._root / 'Tasks' / task['folder_name']
            selected = self._retained_source(task, folder)
            if selected is None:
                return function(task, *args, **kwargs)
            with owner.orch.using_retained_verifications(selected):
                return function(task, *args, **kwargs)

        return owner.orch.versioned(read)


class _CurrentTaskRead:
    """Keep the frozen provider unmodified and bind its orchestration reads."""

    def __init__(self, owner, root):
        self._owner = owner
        self.orch = _CurrentOrchestrationRead(owner, root)
        self._shape_folder = Path(root).absolute() / 'Tasks' / owner.MIGRATION_CAPACITY_TASK_FOLDER
        self._shape_successes = OrderedDict()
        self._shape_lock = Lock()

    def validate_state_shape(self, state, folder, raw_text):
        validate = self._owner.validate_state_shape
        if (Path(folder).absolute() != self._shape_folder or type(raw_text) is not str
                or len(raw_text) <= self._owner.MAX_JSON_BYTES or type(state) is not dict
                or state.get('schema_version') != 2 or type(state.get('orchestration')) is not dict
                or state['orchestration'].get('version') != 1):
            return validate(state, folder, raw_text)
        # Only the exact ordinary compact JSON tree can reuse a successful
        # shape result. The consumers still reopen current and retained bytes.
        if not self._owner._plain_encoding_tree(state):
            return validate(state, folder, raw_text)
        try:
            compact = json.dumps(state, ensure_ascii=False, separators=(',', ':'), allow_nan=False) + '\n'
            raw_bytes = raw_text.encode('utf-8') if compact == raw_text else None
        except (TypeError, ValueError, OverflowError, RecursionError, UnicodeError):
            return validate(state, folder, raw_text)
        if raw_bytes is None:
            return validate(state, folder, raw_text)
        key = digest(raw_bytes)

        with self._shape_lock:
            known = key in self._shape_successes
            if known:
                self._shape_successes.move_to_end(key)
        if known:
            # Reopen the pinned policy and project/path identity on every hit.
            # Identical state bytes retain the ancestry already checked by the
            # owner for this same selected policy.
            policy = self._owner.capacity_policy(folder)
            if policy is not None and len(raw_bytes) <= policy['state_max_bytes']:
                return []
            return validate(state, folder, raw_text)
        issues = validate(state, folder, raw_text)
        if not issues:
            with self._shape_lock:
                self._shape_successes[key] = None
                self._shape_successes.move_to_end(key)
                if len(self._shape_successes) > 16:
                    self._shape_successes.popitem(last=False)
        return issues

    def __getattr__(self, name):
        return getattr(self._owner, name)


class _PublicationTaskReadV2(_CurrentTaskRead):
    """Expose the signed owner's publication input contract on its read-only interface."""

    def __init__(self, owner, root):
        super().__init__(owner, root)
        require(owner.PUBLICATION_READ_VERSION == 2 and callable(owner.check_publication_capture),
                'COLLAB_OWNER_UNSUPPORTED')
        self.PUBLICATION_READ_VERSION = owner.PUBLICATION_READ_VERSION
        self.MAX_JSON_BYTES = owner.PUBLICATION_READ_MAX_BYTES
        self.canonical_default_bytes = owner.MAX_JSON_BYTES

    def validate_state_shape(self, state, folder, raw_text):
        self._owner.check_publication_capture(state, folder, raw_text)
        return super().validate_state_shape(state, folder, raw_text)


def task_module(root):
    """Load only frozen, reviewed bytes from the selected project's actual owner."""
    profile_name, buffers = provider_profile(root)  # Recheck actual bytes before using cached code.
    key = str(Path(root).absolute()) + '|' + profile_name
    with _TASK_LOCK:
        if key not in _TASK_MODULES:
            def controlled_import(name, globals=None, locals=None, fromlist=(), level=0):
                if name == 'importlib.util':
                    return util if fromlist else types.SimpleNamespace(util=util)
                return builtins.__import__(name, globals, locals, fromlist, level)

            class FrozenLoader:
                def __init__(self, path): self.path = path
                def create_module(self, spec): return None
                def exec_module(self, module):
                    module.__file__ = self.path
                    module.__dict__['__builtins__'] = {**vars(builtins), '__import__': controlled_import}
                    exec(compile(buffers[self.path], self.path, 'exec'), module.__dict__)

            def frozen_spec(name, location):
                path = str(Path(location).absolute())
                require(path in buffers, 'COLLAB_OWNER_UNSUPPORTED')
                return importlib.util.spec_from_loader(name, FrozenLoader(path), origin=path)

            util = types.SimpleNamespace(spec_from_file_location=frozen_spec, module_from_spec=importlib.util.module_from_spec)
            source = str(Path(root) / '.agents/skills/agent-task/scripts/task_state.py')
            spec = frozen_spec('collaboration_task_owner_' + digest(key.encode()), source)
            loaded = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(loaded)
            loaded._collaboration_profile = profile_name
            owner_interface(loaded)
            if profile_name in {'current-publication-read-v2', 'current-approved-research-pdf-v1'}:
                _TASK_MODULES[key] = _PublicationTaskReadV2(loaded, root)
            elif profile_name in CURRENT_OWNER_PROFILES:
                _TASK_MODULES[key] = _CurrentTaskRead(loaded, root)
            else:
                _TASK_MODULES[key] = loaded
        return _TASK_MODULES[key]


def owner_interface(owner):
    """Reject unsupported owner editions before any Task/actor gate is invoked."""
    require(callable(getattr(owner, 'validate_state_shape', None)), 'COLLAB_OWNER_UNSUPPORTED')
    orch = getattr(owner, 'orch', None)
    names = ('producer', 'current_subtask', 'require_input_packet',
             'role', 'role_reads', 'candidate_set', 'candidate_current',
             'evidence_current', 'review_set', 'synthesis_current',
             'acceptance_current', 'verified_current')
    require(orch is not None and all(callable(getattr(orch, name, None)) for name in names), 'COLLAB_OWNER_UNSUPPORTED')
    profile = getattr(owner, '_collaboration_profile', 'current')
    require(profile in OWNER_PROFILES, 'COLLAB_OWNER_UNSUPPORTED')
    if profile in CURRENT_OWNER_PROFILES:
        require(callable(getattr(orch, 'versioned', None)), 'COLLAB_OWNER_UNSUPPORTED')
        require(callable(getattr(owner, 'retained_task_verifications', None))
                and callable(getattr(orch, 'using_retained_verifications', None)), 'COLLAB_OWNER_UNSUPPORTED')
    error_type = getattr(orch, 'OrchestrationError', None)
    require(isinstance(error_type, type) and issubclass(error_type, Exception), 'COLLAB_OWNER_UNSUPPORTED')
    return orch


def task_read_limit(owner, folder):
    """Only the exact selected provider can grant a larger canonical read."""
    try:
        policy = owner.capacity_policy(folder) if owner._collaboration_profile in CURRENT_OWNER_PROFILES else None
        if policy is not None:
            return policy['state_max_bytes']
        if isinstance(owner, _PublicationTaskReadV2):
            return owner.canonical_default_bytes
        return owner.MAX_JSON_BYTES
    except owner.TaskError as exc:
        raise CollaborationError('COLLAB_TASK') from exc


class Context:
    def __init__(self, root, task_path, assignment, actor, execution, generation, policy):
        self.root = Path(root).absolute(); parts(task_path)
        require(task_path.endswith('/task.json') and task_path.startswith('Tasks/'), 'COLLAB_TASK')
        self.task_path = task_path; self.folder = self.root / Path(task_path).parent
        self.owner = task_module(self.root); self.orch = owner_interface(self.owner)
        raw = read_bytes(self.root, task_path, task_read_limit(self.owner, self.folder))
        self.task_sha256 = digest(raw)
        try:
            self.task = json.loads(raw)
            if self.owner._collaboration_profile in CURRENT_OWNER_PROFILES:
                self.owner.state_capacity(self.task, self.folder)
            require(not self.owner.validate_state_shape(self.task, self.folder, raw.decode('utf-8')), 'COLLAB_TASK')
            require(self.task['schema_version'] == 2, 'COLLAB_LEGACY')
            self.o = self.task['orchestration']
            self.profile = self.owner._collaboration_profile
            require(self.o.get('version', 1) in OWNER_PROFILES[self.profile]['versions'], 'COLLAB_OWNER_UNSUPPORTED')
            require(self.o['execution_id'] == execution and type(generation) is int and self.o['generation'] == generation, 'COLLAB_STALE')
            self.a = self.call('producer', assignment)
            require(self.a['native_id'] == actor, 'COLLAB_IDENTITY')
            self.validate_actor()
            self.manager = assignment == self.o['manager_id'] and actor == self.o['writer']
            if self.a['subtask_id'] is not None:
                self.call('current_subtask', self.a['subtask_id'], self.task, self.root, self.folder)
                self.call('require_input_packet', self.a, self.task, self.root, self.folder)
            self.assignment = assignment; self.actor = actor
            self.policy_ref = policy
            data = reference(self.root, policy)
            self.policy = json.loads(data)
            self._policy()
        except self.owner.TaskError as exc:
            raise CollaborationError('COLLAB_TASK') from exc
        except (KeyError, TypeError, ValueError, OSError) as exc:
            if isinstance(exc, CollaborationError):
                raise
            raise CollaborationError('COLLAB_BINDING') from exc

    def validate_actor(self):
        def check(task):
            # A confirmed running manager can retain its role selection after
            # additive changes to the catalog. Other assignments stay strict.
            retained_manager = (
                self.profile in {'current-goal-capacity-manager', 'current-vacuum-clock-capacity',
                                 'current-publication-read-v2', 'current-approved-research-pdf-v1'}
                and self.o['version'] == 1 and self.o['stage'] == 'active'
                and self.a['state'] == 'active' and self.a['function'] == 'manager'
                and self.a['subtask_id'] is None and self.a['assignment_id'] == self.o['manager_id']
                and self.a['native_id'] == self.o['writer']
            )
            if retained_manager:
                self.orch.role(self.a['role'], self.root, allow_catalog_additions=True)
            else:
                self.orch.role(self.a['role'], self.root)
            if self.profile == 'depot-v1':
                # The pinned v1 owner acknowledges its role pair; it does not
                # expose the v2 current-input acknowledgement API. Preserve
                # that distinction and recheck actual bound input bytes.
                self.orch.role_reads(self.a, self.a['role_reads'])
                for ref in self.a['context']:
                    reference(self.root, ref)
            else:
                self.orch.role_reads(self.a, self.a['role_reads'], current_input=True)
        try:
            (self.orch.versioned(check) if self.profile in CURRENT_OWNER_PROFILES else check)(self.task)
        except (self.orch.OrchestrationError, ValueError, KeyError, OSError) as exc:
            raise CollaborationError('COLLAB_IDENTITY') from exc

    def current(self):
        require(task_module(self.root) is self.owner, 'COLLAB_OWNER_UNSUPPORTED')
        require(digest(read_bytes(self.root, self.task_path, task_read_limit(self.owner, self.folder))) == self.task_sha256, 'COLLAB_STALE')
        reference(self.root, self.policy_ref)
        self.validate_actor()

    def call(self, name, *args):
        # Preserve the selected protected version 2 live-context requirements.
        def invoke(task):
            return getattr(self.orch, name)(task['orchestration'], *args)
        try:
            return (self.orch.versioned(invoke) if self.profile in CURRENT_OWNER_PROFILES else invoke)(self.task)
        except (self.orch.OrchestrationError, ValueError, KeyError, OSError) as exc:
            raise CollaborationError('COLLAB_GATE') from exc

    def scope(self, raw, mode='reads'):
        parts(raw)
        return any(raw == p or raw.startswith(p.rstrip('/') + '/') for p in self.a['fit'][mode])

    def writable(self, raw):
        self.current()
        require(self.a['state'] == 'active' and self.o['stage'] == 'active', 'COLLAB_LEASE')
        require(self.scope(raw, 'writes'), 'COLLAB_SCOPE')
        require(not any(raw == p or raw.startswith(p.rstrip('/') + '/') for p in ['AGENTS.md','ROLE.md','SOUL.md','SPECS.md','Roles','Tasks/INDEX.md',self.task_path]), 'COLLAB_SCOPE')
        if self.a['subtask_id']:
            own_candidate_board = (
                self.a['function'] in ('solver', 'reviewer', 'senior')
                and (raw == self.namespace or raw.startswith(self.namespace + '/'))
            )
            for p in self.o['subtasks'][self.a['subtask_id']]['baseline']['protected']:
                # The policy already binds candidate boards to their fixed
                # assignment work roots. Keep every narrower protection.
                if p == 'Tasks' and own_candidate_board:
                    continue
                require(raw != p and not raw.startswith(p.rstrip('/') + '/'), 'COLLAB_SCOPE')

    def _policy(self):
        p = self.policy
        exact(p, ('version','project','task','execution','generation','manager','participants','subtasks','bounds','topology'))
        require(p['version'] == 1 and type(p['version']) is int, 'COLLAB_VERSION')
        require((p['project'],p['task'],p['execution'],p['generation'],p['manager']) == (str(self.root),self.task['task_id'],self.o['execution_id'],self.o['generation'],self.o['manager_id']), 'COLLAB_BINDING')
        require(p['topology'] == 'common-store-cooperative', 'COLLAB_TOPOLOGY')
        matching = [art for art in self.o['artifacts'].values() if str(Path(self.task_path).parent / art['path']) == self.policy_ref['path'] and art['sha256'] == self.policy_ref['sha256']]
        require(len(matching) == 1 and matching[0]['assignment_id'] == self.o['manager_id'] and matching[0]['generation'] == self.o['generation'], 'COLLAB_POLICY')
        if self.manager:
            require(self.a['state'] in ('active','completed'),'COLLAB_OWNER')
        if not self.manager:
            st = self.o['subtasks'][self.a['subtask_id']]
            require(self.policy_ref in self.a['context'] and self.policy_ref in st['baseline']['inputs'], 'COLLAB_INPUT')
        require(type(p['participants']) is dict and self.assignment in p['participants'] and len(p['participants']) <= 200, 'COLLAB_POLICY')
        for aid, entry in p['participants'].items():
            identifier(aid); exact(entry, ('namespace','subtask_id')); parts(entry['namespace'])
            require(entry['namespace'].endswith('/collaboration'), 'COLLAB_NAMESPACE')
            if aid in self.o['assignments']:
                a = self.o['assignments'][aid]
                require(a['subtask_id'] == entry['subtask_id'] and a['generation'] == self.o['generation'], 'COLLAB_STALE')
                require(any(entry['namespace'] == w or entry['namespace'].startswith(w.rstrip('/')+'/') for w in a['fit']['writes']), 'COLLAB_SCOPE')
                if a['function'] in ('solver','reviewer','senior'):
                    expected = str(Path(self.task_path).parent / 'artifacts/orchestration/work' / aid / 'collaboration')
                    require(entry['namespace'] == expected, 'COLLAB_NAMESPACE')
        self.namespace = p['participants'][self.assignment]['namespace']
        require(type(p['subtasks']) is dict, 'COLLAB_POLICY')
        for sid, rule in p['subtasks'].items():
            identifier(sid); exact(rule, ('phase','audience','independent_first_pass','reviewer_first_pass','exchange_stop'))
            require(rule['phase'] in ('independent','peer-exchange','review','component','integration'), 'COLLAB_PHASE')
            require(type(rule['independent_first_pass']) is bool and type(rule['reviewer_first_pass']) is bool, 'COLLAB_POLICY')
            require(type(rule['audience']) is list and set(rule['audience']) <= set(p['participants']) and len(rule['audience']) <= 200, 'COLLAB_AUDIENCE')
            require(isinstance(rule['exchange_stop'], str) and 0 < len(rule['exchange_stop']) <= 2000, 'COLLAB_POLICY')
        exact(p['bounds'], ('record_bytes','output_bytes','page_items'))
        for key, cap, minimum in [('record_bytes',250000,1024),('output_bytes',32768,512),('page_items',200,1)]:
            require(type(p['bounds'][key]) is int and minimum <= p['bounds'][key] <= cap, 'COLLAB_BOUND')

    def binding(self):
        return dict(version=1, project=str(self.root), task=self.task['task_id'], execution=self.o['execution_id'], generation=self.o['generation'], assignment=self.assignment, native_id=self.actor, policy_sha256=self.policy_ref['sha256'])

    def candidates(self, sid):
        return self.call('candidate_set', sid, self.task, self.root, self.folder)

    def first_review(self, aid):
        a = self.call('producer', aid, 'reviewer')
        st = self.o['subtasks'][a['subtask_id']]
        slot = next(x for x in st['baseline']['slots'] if x['slot'] == a['slot'])
        # Superseded reviews are preserved history, not the recipient's current
        # first assessment. Select the exact current assigned candidate first.
        candidates = [c for c in self.o['candidates'].values()
                      if self.o['assignments'][c['assignment_id']]['subtask_id'] == a['subtask_id']
                      and self.o['assignments'][c['assignment_id']]['slot'] == slot['solver_slot']
                      and c['baseline'] == st['digest'] and c['round'] == st['round']
                      and not any(n['supersedes'] == c['candidate_id'] for n in self.o['candidates'].values())]
        require(len(candidates) == 1, 'COLLAB_GATE')
        candidate = candidates[0]
        self.call('candidate_current', candidate['candidate_id'], self.task, self.root, self.folder)
        reviews = [r for r in self.o['reviews'].values()
                   if r['assignment_id'] == aid and r['candidate_id'] == candidate['candidate_id']
                   and r['baseline'] == st['digest'] and r['round'] == st['round']]
        if not reviews:
            return False
        self.call('evidence_current', reviews[-1]['findings'], self.folder)
        return True

    def eligibility(self, sid):
        """Current canonical gates; no communication field manufactures a pass."""
        self.call('current_subtask', sid, self.task, self.root, self.folder)
        category = self.o['subtasks'][sid]['baseline']['category']
        if category == 'generic':
            return {'category':category,'candidates':[],'reviews':[]}
        cids = self.candidates(sid)
        rids = self.call('review_set',sid,cids,self.root,self.folder)
        current = [syn for syn in self.o['syntheses'].values() if self.o['assignments'][syn['assignment_id']]['subtask_id'] == sid and syn['baseline'] == self.o['subtasks'][sid]['digest'] and syn['round'] == self.o['subtasks'][sid]['round'] and set(syn['candidate_ids']) == set(cids) and set(syn['review_ids']) == set(rids)]
        if current:
            selected = current[-1]
            self.call('synthesis_current', selected['synthesis_id'], self.task,self.root,self.folder)
            accepted = [x for x in self.o['acceptances'].values() if x['synthesis_id'] == selected['synthesis_id']]
            if accepted: self.call('acceptance_current', accepted[-1]['acceptance_id'],self.task,self.root,self.folder)
        return {'category':category,'candidates':cids,'reviews':rids}
