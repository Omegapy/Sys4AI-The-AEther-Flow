# Removing the human-facing apps from the ontology system: findings and recommendations

11 December 2026. This is a proposal for your decision. Nothing in the project was changed. This report and one patch file beside it are new, untracked files.

## What I understood you to want

You want the ontology system to serve agents only. Here "ontology system" means the Sys4AI software that stores sourced definitions and relationships for the project, not the Æther-Flow physical ontology. Any app built so that a person can browse that system should go. A person who has a question asks an agent, and the agent uses the ontology.

You were not sure of the app's name and thought it might be "Project App Setup HTML".

I did not read this as a request to remove the ontology's records, the lookup commands agents use, the generated wiki pages, or the HTML twins of governance files in `HUMAN/`. If any of that is wrong, the recommendations change.

## Short answer

The ontology skill contains three browser apps, not one. The two that still run share one front-end build and one local web service, so they come out together. The third is already retired, and only its leftover files remain.

`Project App Setup.html` is not the app. It is a help page that the launcher opens when the app cannot start.

Agents do not use any of the three. I traced the lookup commands agents run, and none of them reads the apps' content. The only link is a fingerprint: the ontology hashes every helper file whose name starts with `ontology`, and eight app files match that pattern.

The apps can be removed in one ordinary commit of 119 deleted files and about 20 edited files. The removal has three known consequences, each handled by the existing commit workflow:

1. The ontology's generated views must be rebuilt.
2. Ontology records cite five documents that must be edited, in 40 places. Those records must be published again with the new file fingerprints.
3. Three or four saved memory lessons about the app must be retired or rewritten.

Three helper files that mention the apps are fingerprint-locked by the project's action guards. I recommend leaving those three alone. Editing any of them without a separate approved repair would block every guarded write in the project.

I rehearsed the removal in a throwaway copy. Lookups, validation and the rebuild worked. No surviving test changed its result.

## What is implemented

All three apps live in the ontology skill, `.agents/skills/ontology/`. A skill is a folder of instructions and helper scripts that agents use.

| App | What a person sees | How it starts | State |
| --- | --- | --- | --- |
| Project app | Home, Work (Tasks, requirements, plans), Project knowledge, Lessons and decisions, search, source previews, PDF open and download | Double-click `Launch Project.command`, or run `scripts/project_app.py --open` | Installed and running on this machine |
| Project Knowledge Explorer | Overview, Terms, Processes, and a graph Map with an equivalent List | `scripts/ontology.py explore --open` | Installed |
| Workbench | The earlier browser page for writing ontology proposals | `scripts/ontology.py workbench` | Retired. The command only returns the error `workbench_retired`, but the service code, six page assets and the tests are still present |

The Project app is wider than the ontology. It is a reader for the whole project, and it shows the ontology through the Explorer. It still belongs to this removal for two reasons. Its code sits in the ontology skill and uses the Explorer's service to run, so it cannot work once the Explorer is gone. Your reason for removing the Explorer, that a person can ask an agent, applies to it equally.

The front end is TypeScript built with Vite, with the Cytoscape library for the graph. One build serves both the Explorer and the Project app. The back end is a Python web service that listens only on this machine.

### Files

| Part | Location | Tracked files | Lines |
| --- | --- | ---: | ---: |
| Front-end source, build settings, built bundle, front-end tests, licence notices | `.agents/skills/ontology/explorer/` | 67 | 10,414 |
| Workbench page assets | `.agents/skills/ontology/workbench/` | 6 | 287 |
| Project app starter files and helper fingerprints | `.agents/skills/ontology/assets/project-app/` | 5 | 425 |
| Explorer service | `scripts/ontology_explorer*.py` | 7 | 3,636 |
| Project app readers | `scripts/project_app*.py` | 7 | 1,267 |
| Workbench service | `scripts/ontology_workbench.py` | 1 | 190 |
| Tests for the three apps | `tests/test_explorer_*.py`, `test_project_app_*.py`, `test_workbench_security.py`, two support files | 15 | 3,076 |
| App contracts and operating guides | `references/explorer-*.md`, `references/project-app-*.md` | 4 | 742 |
| Launcher, help page, two settings files | project root: `Launch Project.command`, `Project App Setup.html`, `project-app.json`, `ontology-explorer.yaml` | 4 | 654 |
| App data schemas and starter settings | `reference-assets/ONTOLOGY-depo/schema/explorer-v1.json`, `schema/project-app-v1.json`, `starter/ontology-explorer.yaml` | 3 | 6,717 |
| Total to delete | | 119 | about 27,400 |

For scale, the 15 app scripts hold 5,093 lines and the 40 helper scripts that remain hold 8,558. The apps are about 37% of the ontology skill's Python.

Two more pieces mention the apps and are not in the delete list. The project setup skill, `init-new-project`, has a module that installs the Project app into projects. The folder `control_records/ontology/explorer-builds/` holds one build receipt. I recommend leaving both, for reasons given below.

## What state the apps are in today

I observed each of these on 11 December.

1. The Project app's service is running. It started on 7 December at 21:11, has process number 17607 with one worker, and listens on `127.0.0.1:58252`. I did not start it and did not stop it.
2. Its private session files sit in `.sys4ai/project-app/`. That folder is untracked and is not in `.gitignore`, so a broad `git add` could pick up session credentials.
3. Two of the Project app's readers no longer match the project. The app keeps fingerprints of the helper scripts it is allowed to run, in `assets/project-app/owner-compatibility.json`. Today one memory script differs from its fingerprint, and 25 of the 31 Curator files it lists no longer exist. By the app's own rule in `project_app_work.py`, the memory view then reports "incompatible" and the Curator view "unavailable". I compared the files; I did not open the app to watch it fail.
4. The front-end folder has loose ends. Two tracked bundle files are deleted in the working tree and not committed. Two untracked build folders, `.science-provider-*`, hold 684 KB each. The ignored `node_modules` folder holds 65 MB.
5. The app tests are mostly failing. In my copy of the current commit, the ontology test suite ran 365 tests, and 97 of them failed or errored. Of those, 80 belong to the apps: 76 in the app test files and 4 workbench probes in the two health test files. Ten, in `test_workbench_security.py`, cannot pass since the workbench was retired.
6. The apps have cost repeated upkeep. `owner-compatibility.json` changed in 16 commits since 4 October, `project-app.json` in 6. Two saved lessons, MEM-20261124-748A0C19 and MEM-20261124-E9694501, record cases where the app's fingerprints rejected or complicated an unrelated change.

Items 3, 5 and 6 are the practical case for removal beyond your stated reason. The apps are coupled to helper scripts, policies and ontology records through fingerprints, so work elsewhere keeps breaking them.

## What agents use, and what I checked

Agents reach the ontology through `scripts/ontology.py` with the commands `term`, `search`, `read`, `neighbors`, `path`, `capability`, `knowledge`, `health` and `validate`, and through the build and publish commands. None of these calls app code.

I ran six of the lookup commands, plus `health`, `validate` and `advanced-health`, under a wrapper that records every file the command opens. Each one opened exactly eight app files: the seven `ontology_explorer*.py` scripts and `ontology_workbench.py`. It opened them only to hash them.

The reason is in `ontology_core.py`, lines 388 and 406. The ontology takes a fingerprint of its own state, and that fingerprint includes every file in the scripts folder whose name matches `ontology*.py`. The generated views record the fingerprint they were built from. So deleting those eight files, or editing `ontology.py`, makes every generated view out of date until it is rebuilt. The Project app's scripts are named `project_app*.py`, do not match, and do not affect the fingerprint.

I also traced the Task helper. Validating all 30 Tasks, and validating and showing the two Tasks whose code names app files, opened no app file.

## Five things that shape how to remove it

### 1. The generated views go out of date

The ontology keeps three generated views: a compiled graph, the wiki pages in `ONTOLOGY/WIKI/`, and links to memory records. After the removal, `health` reports all three as stale. They are rebuilt with `compile`, `build-wiki` and `link-memory`.

### 2. Forty source citations point at documents that must change

An ontology record names the file and lines it was taken from, together with that file's fingerprint. When the file changes, the record's source is reported stale, and the rebuild commands refuse to run until the record is published again with the new fingerprint. Publication is the approved route for changing ontology records, and it needs a current grant.

| Document that must be edited | Citations | Where they are |
| --- | ---: | --- |
| `.agents/skills/ontology/SKILL.md` | 9 | 6 in `ONTOLOGY/modules/project/project.jsonld`, 3 in `ONTOLOGY/bindings/bindings.jsonld` |
| `README.md` | 26 | both files |
| `docs/sys4ai-runtime.md` | 2 | `bindings.jsonld` |
| `docs/physics-status-and-capabilities.md` | 2 | `bindings.jsonld` |
| `docs/physics-builds-and-recovery.md` | 1 | `bindings.jsonld` |

The README citations use line numbers. If the two README edits change wording without adding or removing lines, only the fingerprint needs updating. The three `docs/` citations cover the whole file by line range, so their ranges must be updated as well.

This is routine here. The commits of 10 December that shortened the governance files did the same thing.

### 3. Some helper files are fingerprint-locked

The project has action guards. Before a helper script writes a shared record, a guard compares a set of helper scripts against recorded fingerprints. The list is in `control_records/ontology/guard-bootstrap/ONTGUARD-CLAUDE-CODE-DIRECTOR-OBSERVATION-adapters.json` and its companion bootstrap file. From reading `ontology_guards.py`, lines 662 to 691, every guarded write rereads every locked file. One changed file stops guarded writes to Tasks, memory, requirement documents, plans, roles and the ontology, until an approved guard repair is done.

Fourteen scripts are locked. Three of them mention the apps:

| Locked file | What it says about the apps |
| --- | --- |
| `.agents/skills/ontology/scripts/ontology_guards.py`, line 803 | Accepts `workbench` as a profile name |
| `.agents/skills/ontology/scripts/ontology_profiles.py`, line 157 | Accepts `workbench` as a profile name |
| `.agents/skills/init-new-project/scripts/init_new_project.py`, lines 129, 193, 2899, 2903 | Loads the Project app setup module and offers `assess-project-app` |

The removal below touches none of the fourteen.

### 4. Saved memory lessons refer to the apps

Project memory keeps lessons with their sources. Four active lessons are affected.

| Lesson | Effect |
| --- | --- |
| MEM-20261210-521BC4D8, "Align process watchdogs across worker and caller" | Cites `references/explorer-contract.md`, which is deleted, and lines 227 to 230 of the runtime guide, which change. Needs a successor or retirement |
| MEM-20261124-748A0C19, "Check Project App owner pins before changing role assets" | No longer applies. Retire, or keep only the part about the memory helper |
| MEM-20261124-E9694501, "Requalify both receivers after a publication reader change" | One of its two receivers is the Project app. Rewrite for the remaining one |
| MEM-20261209-FB3586F4, "Install guarded dependencies before their importers" | Mentions the Project app in passing. Probably no change |

Memory changes only through the memory helper, and the knowledge review of the commit decides them. Knowledge review is the stage of the commit workflow in which a reviewer subagent decides what memory and ontology updates a commit needs.

### 5. The setup tool and the parent repository still know the apps

The project was set up from a Template project in the parent Sys4AI repository. Three facts follow.

- The setup receipt, `control_records/project-setup.json`, lists about 110 app files as installed on 2 October. It is a record of what happened, and it should stay as written.
- The setup skill in this project will report the Project app as missing after the removal. Its check of the advanced ontology package will also list the seven workbench files as missing.
- The parent repository, its Template project and the Mathematics project all still contain the same three apps. I checked for the files and found them in each. A new project created from the Template will get the apps. This project's copy is not updated automatically from the Template, so the apps will not come back here unless someone runs an explicit adoption.

## Recommended removal

I recommend one source commit that contains every deletion and every edit that is not fingerprint-locked. One commit means one knowledge review, one ontology publication, one rebuild and one round of twin updates. Splitting code from documents would make the reviewer handle the watchdog lesson twice and would leave the documents describing a launcher that no longer exists in between.

### Before the commit

1. Stop the running service. The stop command is part of what gets deleted, so this comes first.

   ```bash
   .venv/bin/python -I -S -B .agents/skills/ontology/scripts/project_app.py --project-root . --stop
   ```

2. Decide what happens to the changes already waiting in the working tree. `git status` shows edits to three project-commit files and to memory projections that are not part of this work. The removal commit should select only its own paths.
3. Confirm that no Task is open. Today there are 30 Tasks, all completed.

### Delete

Delete the 119 tracked files in the table under "Files". In full:

- the folders `explorer/`, `workbench/` and `assets/project-app/` in the ontology skill;
- the scripts `ontology_explorer.py`, `ontology_explorer_assets.py`, `ontology_explorer_health.py`, `ontology_explorer_read.py`, `ontology_explorer_snapshot.py`, `ontology_explorer_source.py`, `ontology_explorer_worker.py`, `project_app.py`, `project_app_capabilities.py`, `project_app_core.py`, `project_app_knowledge.py`, `project_app_search.py`, `project_app_sources.py`, `project_app_work.py` and `ontology_workbench.py`;
- the tests `test_explorer_assets.py`, `test_explorer_health.py`, `test_explorer_processes.py`, `test_explorer_read.py`, `test_explorer_search.py`, `test_explorer_security.py`, `test_explorer_service.py`, `test_explorer_sessions.py`, `test_explorer_snapshot.py`, `test_explorer_sources.py`, `test_project_app_readers.py`, `test_project_app_service.py`, `test_workbench_security.py`, `explorer_support.py` and `workbench_fixture.py`;
- the references `explorer-contract.md`, `explorer-operations.md`, `project-app-contract.md` and `project-app-operations.md`;
- in the project root, `Launch Project.command`, `Project App Setup.html`, `project-app.json` and `ontology-explorer.yaml`;
- in `reference-assets/ONTOLOGY-depo/`, `schema/explorer-v1.json`, `schema/project-app-v1.json` and `starter/ontology-explorer.yaml`.

### Edit the ontology skill

These ten edits are in `rehearsed-edits.patch`, next to this report. The patch applies cleanly to the current working tree; I checked with `git apply --check` and did not apply it.

| File | Change |
| --- | --- |
| `scripts/ontology.py` | Remove the reader launch code at lines 3 to 97 and the `explore` and `explorer-health` commands at lines 176 to 181 and 230 to 231 |
| `scripts/ontology_advanced_cli.py` | Remove the retired `workbench` command at lines 12, 62 and 166 to 168, and the `workbench_url` argument at line 73 |
| `scripts/ontology_health.py` | Remove the `--workbench-url` option and stop pointing the retired workbench profile at `explorer-health` |
| `tests/test_curator_local_edition.py` | Drop the import of the Explorer snapshot. Replace the one test that used it with a test that still checks recovery is repeatable and completes |
| `tests/test_health_contract.py` | Remove the two tests that start or probe the workbench service |
| `tests/test_health_review_regressions.py` | Remove the two tests that probe the workbench service |
| `SKILL.md` | In the "Look up" row, remove the Explorer link and `explore --open` |
| `README.md` | Remove the Explorer paragraph, lines 44 to 48 |
| `references/commands.md` | Shorten the workbench note at lines 34 to 37, remove the `workbench` paragraph at lines 224 to 227, remove the "Project Knowledge Explorer" section at lines 271 to 327 |
| `references/verification.md` | Remove the workbench sentence at lines 47 to 48 and the `test_workbench_security.py` table row |

### Edit the project documents

These edits are not in the patch and were not rehearsed. `README.md` and the `docs/` files are yours to word, so treat the list as where to cut, not final text.

| File | Lines | Change |
| --- | --- | --- |
| `README.md` | 73 | Remove the sentence that begins "A local browser-based Project app" |
| `README.md` | 75 | Remove the sentence "The Project app is a reader; opening it does not start research or approve a result." |
| `docs/sys4ai-runtime.md` | 71 to 80 | Remove the launch instruction and command |
| | 227 to 234 | Rewrite the watchdog paragraph without the Project app, the Explorer connection and the browser client |
| | 243, 246 | Remove the launch command and the two sentences about closing the session and stopping the app |
| | 250 to 252 | Remove the sentence about the app front end |
| | 260 | The last section named is no longer "Shared Project app" |
| | 379 to 404 | Remove the section "Project Knowledge Explorer" |
| | 418 to 438 | Remove the section "Shared Project app" |
| `docs/physics-status-and-capabilities.md` | 11 to 18, 20 to 23, 28, 87 to 90 | The opening describes the project through the app's views and buttons. Rewrite those passages around the files themselves |
| `docs/physics-builds-and-recovery.md` | 231 to 240, 285 to 287 | Remove the paragraph on reader compatibility data and the sentence on the Project app |
| `reference-assets/ONTOLOGY-depo/README.md` | 13 to 18 | Remove the Explorer paragraph |
| `reference-assets/ONTOLOGY-depo/advanced-profile.md` | 11 to 12 | Drop the Explorer remark |
| `reference-assets/ONTOLOGY-depo/proposal-workflow.md` | 84 to 95 | Remove or shorten "Browser entry and retained local helpers" |
| `reference-assets/ONTOLOGY-depo/publication-and-recovery.md` | 83 | Drop "read-only Explorer entry" |
| `reference-assets/ONTOLOGY-depo/state-paths.md` | 35 to 37 | Drop the workbench session files sentence |
| `.agents/skills/agent-task/references/task-capacity-exceptions.md` | 157 to 159, 175 to 176, 190 to 191 | Drop "and Project App" from three sentences |

`docs/initialization-history.md` describes past setup editions. Leave it.

### Check, commit and let the workflow finish

1. Run the ontology tests and `ontology.py health`. Expect `health` to report "degraded" at this point, with stale sources and three stale views. That is the expected state before publication.
2. Commit through the project commit workflow with an exact selection of the paths above.
3. In the knowledge review of that commit:
   - publish the 40 source citations again with the new fingerprints and line ranges;
   - run `compile`, `build-wiki` and `link-memory`;
   - decide the four memory lessons.
4. The documentation stage then rebuilds two HTML twins, for the ontology skill's `SKILL.md` and `README.md`.
5. Run `ontology.py health` again. It should report "ready".

According to `CLAUDE.md`, a Director grant for ontology publication can be made from Claude Code. I did not exercise that route in the rehearsal.

### Clean up outside Git

Git does not remove ignored or untracked files, so three things stay on disk after the commit:

- `.agents/skills/ontology/explorer/node_modules/`, 65 MB, ignored;
- `.agents/skills/ontology/explorer/.science-provider-1esguobi/` and `.science-provider-xgg2paie/`, untracked;
- `.sys4ai/project-app/`, two private session files, untracked.

Delete them by hand once the commit is in.

## What to leave alone, and why

| Leave | Reason |
| --- | --- |
| The fourteen fingerprint-locked scripts | A change blocks every guarded write until a guard repair. The cost of leaving them is small: `workbench` stays as a disabled profile name in `ontology-advanced.yaml`, and `advanced-health` keeps reporting it as "retired" |
| `ontology_advanced.py` and the profile schemas in `reference-assets/ONTOLOGY-depo/` | They validate the `workbench` name that the locked files still accept. Keep them consistent |
| The whole `init-new-project` skill | `init_new_project.py` is locked and loads `init_project_app.py` when it starts. Deleting that module would break the setup tool |
| `tools/runtime/runtime-inputs.json` | It lists the launcher with a fingerprint. Three physics runtime records store this file's own fingerprint. My search found no code that reads the file, so a stale row is harmless. Correct the row the next time the physics runtime record is issued |
| `control_records/`, Tasks, requirement documents, plans, `Verification/` | These are history. Shared records change only through their helper scripts |
| `agent-task/scripts/orchestration_state.py`, lines 1979 to 1987 | Two app paths are named there for one completed Task, TASK-20261115-13533EC8. Validation did not open them. If that Task is ever reopened, check this first |
| `ONTOLOGY/WIKI/` | 570 generated Markdown pages. It is a set of files, not an app. The commit workflow publishes and checks it, so removing it is a separate and larger decision |
| `HUMAN/` | The HTML twins of governance files belong to the documentation stage, not to the ontology |

### If you later want every trace gone

A single guard repair could remove the `workbench` profile name and the Project app setup module. It would rewrite three locked files and their fingerprints together, through `guard-preview` and `guard-apply` with a setup grant. The project last did a guard repair on 8 December. I recommend deferring this. The gain is cosmetic, and the same change is better made first in the parent repository, where these files come from.

## What the rehearsal showed

I made a throwaway copy of the current commit, add286a03a, in the session scratch folder. The copy leaves out `Tasks/`, `Evidence/` and most of `Verification/`. It keeps the files there that the ontology and the guards cite. I applied the 119 deletions and the ten skill edits there. The project itself was not touched.

| Check in the copy | Before | After |
| --- | --- | --- |
| `ontology.py health` | ready | degraded, then ready after re-binding and rebuild |
| Helper files in the ontology fingerprint | 47 | 39 |
| `ontology.py validate`, `check_ontology.py` | pass | pass |
| `term`, `search`, `capability`, `knowledge` | work | work |
| `explore`, `workbench` | start or report retired | rejected as unknown commands |
| Guard fingerprints | not measured in the copy; current in the project today | current |
| Ontology tests run | 365 | 207 |
| Tests that fail or error | 97 | 17 |
| Test run time | 3 min 46 s | 1 min 46 s |
| Surviving tests whose result changed | | 0 of 206 |
| HTML twins needing an update | 0 | 2, both for the ontology skill |

Three limits apply to these results.

- I emulated the ontology publication by writing the new fingerprint into the nine records for `SKILL.md` directly. That is acceptable in a throwaway copy and is not the project route. The real publication, with its grant and guard check, was not exercised.
- The copy has no standards environment, so the guard check there could confirm the fingerprints and nothing more. In the real project today the guards report "ready".
- The rebuild in the copy changed the compiled graph and index, the memory links, three manifests and ten wiki pages.

The 17 tests that still fail did so before the removal as well, and the removal does not cause them. Thirteen are in `test_curator_integration.py`, which copies `curate/references/session-maintenance.md`. That file was deleted on 8 December in commit bd61eb913a. Three are in `test_guard_engine.py` and one is in `test_authority.py`. I did not trace those four, and I cannot say whether they also fail outside my sandbox. The test runner's own tally counts sub-cases separately and reads 111 before and 25 after.

The copy, the logs and the scripts are in `/private/tmp/claude-501/s/404974802669/scratchpad/`. That folder can be cleared by a restart. The patch beside this report is the durable part.

## What a person loses and keeps

After the removal a person can no longer browse Tasks, ontology terms or memory lessons in a browser, and the Open PDF and Download PDF buttons are gone.

A person still has the PDF papers and their Typst sources, the README, the documents in `docs/`, the HTML twins in `HUMAN/`, the wiki pages in `ONTOLOGY/WIKI/`, and an agent to ask.

## Decisions for you

1. Scope. I recommend removing all three apps, including the Project app. If you want to keep a browser reader for manuscripts and Tasks, say so. It would have to be rebuilt without the Explorer service, which is a new piece of work and not a removal.
2. Go-ahead. On your word I can make the change in the working tree, run the checks and stop before the commit for your review of the wording in `README.md` and `docs/`.
3. The parent Sys4AI repository. The Template still installs the apps into new projects. Removing them there is separate work in another repository.
4. The locked leftovers. I recommend leaving them.

## Two ideas of my own

Both are proposals. Neither was tested.

**Fingerprint by a named list, not by file name pattern.** This one is argued from the code. `ontology_core.py` fingerprints every `ontology*.py` file. That is why eight app files were tied to agent lookups at all, and why deleting them forces a rebuild. A list of the modules that actually shape lookup and generated output would stop unrelated code from making the views stale again. The list can be derived from what `ontology.py` imports, so a module cannot be left out by accident. The change is two lines in a file that is not locked, plus one rebuild.

**Make the test suite a usable signal again.** This one is an observation with a suggestion. The suite fails at the current commit for reasons unrelated to the apps, so "tests pass" cannot serve as an acceptance check today. After the removal 17 tests still fail, and 13 of them have one cause that I traced. Fixing those would give later changes to the ontology skill a clean before-and-after comparison.

## What I did not check

- I did not open either app in a browser.
- I did not run the tests of the `init-new-project` skill or the tests in the root `tests/` folder. My search found no reference to the apps in the root tests.
- I did not run a physics build or a manuscript delivery. My statement about `runtime-inputs.json` rests on a search for code that reads it.
- I did not run the real ontology publication, the memory helper or the commit workflow.
- Two things I noticed are outside this work. The ontology's semantic search index is stale today, so `advanced-health` reports "degraded" before any change. The setup tool's own ontology checks fail today with "paths must not cross symbolic links".
