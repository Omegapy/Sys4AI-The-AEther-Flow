"""Actual disposable Git/queue behavior; budget fixtures do not certify a live AI host."""
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch

SOURCE=Path(os.environ['SYS4AI_CURATOR_TEST_SOURCE']).resolve(strict=True)
WORK=Path(os.environ['SYS4AI_CURATOR_TEST_WORK']).resolve(strict=True)
sys.path.insert(0,str(SOURCE/'SKILLS-depo/curate/scripts'))
from curator_session import collect, configuration, dispatch, effective_policy, DEFAULTS
from curator_policy import digest
from curator_queue import DeliveryQueue
from curator_integration import content_hash
from curator_git import LocalGit
NOW='2026-09-12T22:00:00+00:00'
GIT=str(Path(shutil.which('git')).resolve())


def setup(root, *, count=1):
    policy=json.loads((SOURCE/'CURATION-depo/starter/curator.yaml').read_text())
    policy['project'].update(id='session-fixture',coordination_root=str(root))
    (root/'curator.yaml').write_text(json.dumps(policy))
    session=deepcopy(DEFAULTS);session.update(project_id='session-fixture',enabled=True)
    (root/'curator-session.yaml').write_text(json.dumps(session))
    (root/'project.json').write_text(json.dumps({'schema_version':1,'project_id':'session-fixture'}))
    for n in range(count):(root/f'file-{n}.txt').write_text('Original ordinary text.\n')
    def git(*args):subprocess.run([GIT,'-C',str(root),*args],check=True,capture_output=True,timeout=20)
    git('init');git('add','.');git('-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-m','Initial fixture')
    return session


def tree(root):return {p.relative_to(root).as_posix():content_hash(p.read_bytes()) for p in root.rglob('*') if p.is_file()}


class SessionMaintenanceTests(unittest.TestCase):
    def test_catch_up_reuse_consumption_return_and_opt_out(self):
        with tempfile.TemporaryDirectory(dir=WORK) as raw:
            root=Path(raw);session=setup(root)
            from curator import metadata_status
            from curator_policy import load_policy
            before=tree(root);status=metadata_status(load_policy(root/'curator.yaml'))
            self.assertEqual(status['state'],'installed_session_enabled');self.assertTrue(status['session']['enabled'])
            self.assertIsNone(status['pending']);self.assertFalse(status['runtime_observed']);self.assertEqual(before,tree(root))
            first=collect(root,git_executable=GIT,now=NOW)
            self.assertEqual(first['state'],'pending_owner');self.assertFalse(first['runtime_observed']);self.assertEqual(first['model_calls'],0)
            self.assertEqual(first['transport_writes'],1);self.assertEqual(first['coverage'],'metadata_only')
            second=collect(root,git_executable=GIT,now=NOW)
            self.assertEqual(second['context'],first['context']);self.assertEqual(second['transport_writes'],0)
            self.assertEqual(first['pending'],second['pending'])
            q=DeliveryQueue(root,'session-fixture',first['context']['repository_id']);event=first['events'][0]
            # A fixture owner reference exercises the queue only, not a live AI operation.
            q.record_delivery(event['event_id'],None,receipt_id='fixture-completed',status='consumed',
                reference={'owner':'project','path':'file-0.txt','sha256':content_hash((root/'file-0.txt').read_bytes())},
                reason='Fixture source review completed',created_at=NOW)
            idle=collect(root,git_executable=GIT,now=NOW);self.assertEqual(idle['state'],'idle');self.assertFalse(idle['notify']);self.assertEqual(idle['transport_writes'],0)
            (root/'file-0.txt').write_text('First later edit.\n');changed=collect(root,git_executable=GIT,now=NOW)
            self.assertEqual(changed['pending'],1);self.assertNotEqual(idle['context'],changed['context'])
            (root/'file-0.txt').write_text('Second later edit, same dirty pathname.\n');again=collect(root,git_executable=GIT,now=NOW)
            self.assertNotEqual(again['context'],changed['context']);self.assertEqual(again['pending'],2)
            for name,sha in before.items():
                if name!='file-0.txt':self.assertEqual(sha,content_hash((root/name).read_bytes()),name)
            session['enabled']=False;(root/'curator-session.yaml').write_text(json.dumps(session));frozen=tree(root)
            disabled=collect(root,git_executable=GIT,now=NOW);self.assertEqual(disabled['state'],'disabled');self.assertEqual(frozen,tree(root));self.assertTrue(disabled['preserve_pending'])

    def test_large_layout_metadata_pages_keep_content_validation_pending(self):
        with tempfile.TemporaryDirectory(dir=WORK) as raw:
            root=Path(raw);setup(root,count=160)
            observer=LocalGit(root,GIT,content_hash(Path(GIT).read_bytes()))
            from curator_policy import PolicyError
            with self.assertRaises(PolicyError) as failure:observer.snapshot()
            self.assertEqual(failure.exception.code,'git_descriptor_limit')
            for n in range(72):(root/f'file-{n}.txt').write_text('Ordinary updated document.\n')
            from curator import metadata_status
            from curator_policy import load_policy
            before=tree(root);status=metadata_status(load_policy(root/'curator.yaml'))
            self.assertEqual(status['state'],'installed_session_enabled');self.assertTrue(status['session']['enabled'])
            self.assertIsNone(status['pending']);self.assertFalse(status['runtime_observed']);self.assertEqual(before,tree(root))
            first=collect(root,git_executable=GIT,now=NOW)
            self.assertEqual(first['state'],'pending_owner');self.assertEqual(len(first['changed_paths']),50)
            self.assertEqual(first['changed_path_count'],235);self.assertTrue(first['source_validation_pending'])
            rows=list(first['changed_paths']);page=first
            while page['next_path_offset'] is not None:
                page=collect(root,git_executable=GIT,now=NOW,path_offset=page['next_path_offset'],expected_snapshot=first['context']['snapshot'])
                self.assertEqual(page['transport_writes'],0);self.assertEqual(first['context'],page['context']);rows+=page['changed_paths']
            self.assertEqual(len(rows),235);self.assertEqual(len({x['paths'][0]['path_b64'] for x in rows}),163)
            for name,sha in before.items():self.assertEqual(sha,content_hash((root/name).read_bytes()),name)

    def test_absent_repository_or_zero_budget_never_claims_runtime(self):
        with tempfile.TemporaryDirectory(dir=WORK) as raw:
            root=Path(raw);session=setup(root);shutil.rmtree(root/'.git')
            result=collect(root,git_executable=GIT,now=NOW)
            self.assertEqual(result['state'],'pending');self.assertFalse(result['runtime_observed']);self.assertFalse((root/'control_records').exists())
            session['bounds']['work_seconds']=0;(root/'curator-session.yaml').write_text(json.dumps(session))
            self.assertEqual(collect(root,now=NOW)['reasons'],['budget_exhausted'])

    def test_dispatch_holds_unavailable_and_exhausted_before_owner_route(self):
        with tempfile.TemporaryDirectory(dir=WORK) as raw:
            root=Path(raw);setup(root);ref=root/'file-0.txt'
            cost={'model_calls':1,'work_seconds':1,'candidate_bytes':1,'concurrent_agents':1}
            def reached(*args,**kwargs):raise RuntimeError('selected current-owner route reached')
            app=SimpleNamespace(policy_path=root/'curator.yaml',accepted={'selected':{'automatic':True,'operation':{'cost':cost}}},run=reached)
            obs=dict(policy_sha256=digest(effective_policy(root)),branch='main',observed_at=NOW,pending_since=NOW,last_catch_up=None,last_dependency=None,
                     usage={k:0 for k in cost},iterations=0,iteration_limit=1,runtime_current=False,
                     evidence=[{'root':str(root),'path':ref.name,'sha256':content_hash(ref.read_bytes())}])
            request={'operation_id':'selected'}
            result=dispatch(app,'update',request,root=root,actor='fixture-only',observation=obs,now=NOW)
            self.assertEqual(result['reasons'],['runtime_unavailable'])
            obs['runtime_current']=True;obs['usage']['model_calls']=2
            self.assertEqual(dispatch(app,'update',request,root=root,actor='fixture-only',observation=obs,now=NOW)['reasons'],['budget_exhausted'])
            obs['usage']['model_calls']=0
            with self.assertRaisesRegex(RuntimeError,'current-owner route reached'):dispatch(app,'update',request,root=root,actor='fixture-only',observation=obs,now=NOW)
            obs['iterations']=1
            self.assertEqual(dispatch(app,'update',request,root=root,actor='fixture-only',observation=obs,now=NOW)['reasons'],['budget_exhausted'])
            obs['iterations']=0;app.run=lambda *args,**kwargs:{'state':'held'}
            self.assertTrue(dispatch(app,'update',request,root=root,actor='fixture-only',observation=obs,now=NOW)['notify'])
            app.run=lambda *args,**kwargs:{'state':'completed'}
            self.assertFalse(dispatch(app,'update',request,root=root,actor='fixture-only',observation=obs,now=NOW)['notify'])


class ScopedArticleSessionTests(unittest.TestCase):
    def test_scoped_article_admission_keeps_validation_and_exact_replay(self):
        project = Path(__file__).resolve().parents[4]
        sys.path.insert(0, str(project / "tests"))
        import test_project_commit as fixture
        from project_commit_flow import checkpoint, read_selected
        from project_commit_git import ScopedCheckpoint, digest as git_digest, encode
        from project_commit_article_operations import ADMIT, GRAPH_ROOT, OPERATIONS, PUBLISH
        from curator_session import dispatch_article

        class ArticleFixture(fixture.CommitTests):
            enrolled = fixture.ScopedCheckpointTests.enrolled
            scoped_anchor = fixture.ScopedCheckpointTests.scoped_anchor

            def json_file(self, name, value):
                return str(self.write("Verification/" + name, encode(value)))

        case = ArticleFixture()
        self.addCleanup(case.doCleanups)
        case.setUp()
        _, ontology = case.load_owners()
        root = case.root
        config = (root / "ontology.yaml").read_bytes()
        now = datetime.now(timezone.utc)
        director = json.loads(config)["publication"]["binding"]["actor_id"]
        authority = {"schema_version": 1, "project_id": "fixture", "project_root": str(root),
                     "actor_id": director, "actor_kind": "director", "task": None,
                     "observed_at": now.isoformat(), "expires_at": (now + timedelta(minutes=4)).isoformat(),
                     "native_receipt": {"tool": "collaboration.list_agents", "result": {
                         "agents": [{"agent_name": director, "agent_status": "running"}]}}}
        authority_path = "fixture-article-authority.json"
        authority_bytes = encode(authority)
        case.write(authority_path, authority_bytes)
        case.enrolled()
        case.write("ontology.yaml", config)
        selection = json.loads((root / "checkpoint-selection.json").read_bytes())
        selection["authority"] = {"path": authority_path, "sha256": git_digest(authority_bytes)}
        selection_bytes = encode(selection)
        case.write("checkpoint-selection.json", selection_bytes)
        case.call("checkpoint-adopt", "--selection", "checkpoint-selection.json",
                  "--selection-sha256", git_digest(selection_bytes), status="adopted")

        policy = {"schema_version": 1, "enabled": True, "project_id": "fixture",
                  "project_root": str(root), "acceptance_routes": ["native-v2"],
                  "source_prefix": "Research/Problems/", "graph_root": GRAPH_ROOT, "operations": OPERATIONS}
        policy_bytes = encode(policy)
        case.write("fixture-article-policy.json", policy_bytes)
        selected = case.article_policy_args({"schema_version": 1, "operation": "adopt-article-publication",
            "project_id": "fixture", "project_root": str(root), "policy_sha256": git_digest(policy_bytes),
            "authority_note": "Exact local article session fixture."})
        case.call("article-policy-adopt", "--policy", selected.policy, "--approval", selected.approval,
                  "--approval-sha256", selected.approval_sha256, "--authority", selected.authority, status="adopted")
        shutil.copytree(project / ".agents/skills/agent-task/scripts", root / ".agents/skills/agent-task/scripts",
                        ignore=shutil.ignore_patterns("__pycache__"))
        handoff = case.article_inputs()
        case.write("article.json", encode(handoff))
        prepared = case.call("begin-article", "--baseline", case.base, "--handoff", "article.json",
                             status="article_ready")
        source = prepared["source_commit"]["source"]
        review, actor = case.start_review(source, article=True)
        primary = case.file_ref(source, handoff["primary_sources"][0]["path"])
        question, answer = "What did the fixture validate?", "A scoped validation finding."
        key = ontology.project_id("article-session-finding", "fixture")
        finding = {"id": "first", "decision": "publish", "reason": "A distinct supported question.",
                   "question": question, "answer": answer, "assumptions": ["Fixture conditions."],
                   "limits": ["The local case."], "sources": [primary], "affected_ids": [key], "prior": [],
                   "records": [{"@id": key, "kind": "instance", "definition": question + " " + answer,
                                "scope_note": "Fixture conditions. The local case.",
                                "sources": [{k: primary[k] for k in ("locator", "path", "sha256")}]}]}
        self.assertEqual(case.deliver(review, actor, findings=[finding], finish=False)["status"], "review_recorded")

        branch = LocalGit(root, GIT, content_hash(Path(GIT).read_bytes())).head()["branch"]
        self.assertEqual(branch, "refs/heads/main")
        curator_policy = json.loads((SOURCE / "CURATION-depo/starter/curator.yaml").read_bytes())
        curator_policy["project"].update(id="fixture", coordination_root=str(root))
        case.write("curator.yaml", encode(curator_policy))
        case.write("curator-session.yaml", encode({**deepcopy(DEFAULTS), "project_id": "fixture", "enabled": True}))
        observed_at = datetime.now(timezone.utc).isoformat()
        observation = {"policy_sha256": digest(effective_policy(root)), "branch": branch, "observed_at": observed_at,
                       "pending_since": None, "last_catch_up": None, "last_dependency": None, "runtime_current": True,
                       "usage": {"model_calls": 0, "work_seconds": 0, "candidate_bytes": 0, "concurrent_agents": 1},
                       "iterations": 0, "iteration_limit": 1,
                       "evidence": [{"root": str(root), "path": authority_path, "sha256": git_digest(authority_bytes)}]}
        observation_path = "session-observation.json"
        case.write(observation_path, encode(observation))
        case.write("wrong-authority.json", authority_bytes)
        collection = {"context": {"project_id": "fixture", "coordination_root": str(root), "branch": branch}}
        anchor = case.scoped_anchor()
        before, index = anchor.read_bytes(), (root / ".git/index").read_bytes()
        wrong = dispatch_article(root, collection, authority="wrong-authority.json", observation=observation_path)
        self.assertEqual(wrong["reasons"], ["schedule_evidence"], wrong)
        self.assertEqual(anchor.read_bytes(), before)
        with patch.object(ScopedCheckpoint, "finish_route", side_effect=OSError("fixture interrupted after admission")):
            interrupted = dispatch_article(root, collection, authority=authority_path, observation=observation_path)
        self.assertEqual(interrupted["reasons"], ["article_session_input"], interrupted)
        pending = read_selected(checkpoint(root))
        operation = pending.active_at(pending.view)
        self.assertIsNotNone(operation)
        key = git_digest(encode({"root": str(root), "view": observation}))
        recorded = pending.state["article_sessions"][key]
        first = recorded["outcome"]
        self.assertEqual((first["operation"], first["state"], first["model_calls"]), (ADMIT, "pending", 0), first)
        config = (root / "ontology.yaml").read_bytes()
        self.assertIn(primary["path"], json.loads(config)["source_allowlist"])
        action = pending.state["reviews"][recorded["source"]]["actions"][ADMIT]
        receipt_path = root / action["result"]["receipt"]["path"]
        receipt = receipt_path.read_bytes()
        later_path = "later-session-observation.json"
        case.write(later_path, encode({**observation, "observed_at": datetime.now(timezone.utc).isoformat()}))
        held_bytes = anchor.read_bytes()
        blocked = dispatch_article(root, collection, authority=authority_path, observation=later_path)
        self.assertEqual(blocked["reasons"], ["checkpoint_operation_pending"], blocked)
        self.assertEqual(anchor.read_bytes(), held_bytes)
        receipt_path.write_bytes(receipt + b"\n")
        try:
            changed = dispatch_article(root, collection, authority=authority_path, observation=observation_path)
            self.assertEqual(changed["reasons"], ["article_admission_changed"], changed)
            self.assertEqual(anchor.read_bytes(), held_bytes)
        finally:
            receipt_path.write_bytes(receipt)
        with patch("project_commit_article_operations.advance", side_effect=AssertionError("duplicated owner effect")):
            second = dispatch_article(root, collection, authority=authority_path, observation=observation_path)
        self.assertEqual(second, {**first, "observation_reused": True})
        settled = read_selected(checkpoint(root))
        self.assertIsNone(settled.active_at(settled.view))
        self.assertEqual(settled.reopen_operation(settled.view, operation_id=operation["id"])["phase"], "complete")
        self.assertEqual(settled.state["reviews"][recorded["source"]]["actions"][ADMIT], action)
        self.assertEqual((root / "ontology.yaml").read_bytes(), config)
        self.assertEqual(receipt_path.read_bytes(), receipt)
        complete = anchor.read_bytes()
        third = dispatch_article(root, collection, authority=authority_path, observation=observation_path)
        self.assertEqual(third, second)
        self.assertEqual(anchor.read_bytes(), complete)
        later = dispatch_article(root, collection, authority=authority_path, observation=later_path)
        self.assertEqual((later["operation"], later["model_calls"]), (PUBLISH, 0), later)
        self.assertEqual((root / ".git/index").read_bytes(), index)
        self.assertEqual(fixture.oid(root), source)


if __name__=='__main__':unittest.main()
