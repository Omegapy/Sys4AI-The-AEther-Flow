def test_actual_family_matrix(self):
    for family in ("memory", "task"):
        with self.subTest(family=family):
            r, owner, operation, target, call, unauthorized = self.fixtures(family)
            definitions_path = r / "reference-assets/ONTOLOGY-depo/actions/contracts-v1.json"
            original_contract = json.loads(definitions_path.read_text())
            invalid, restore, condition = self.natural_invalid(family, r, owner, call)
            before = canonical_snapshot(r, target)
            import ontology_guards
            import ontology_standards
            invoked = []
            backend_observations = []
            real_validate = ontology_standards.validate
            def observed_validate(*args, **kwargs):
                result = real_validate(*args, **kwargs)
                backend_observations.append({"status": result.get("status"), "complete": result.get("complete"), "findings": result.get("findings", [])})
                return result
            real_dispatch = ontology_guards.dispatch
            def observed_dispatch(function, *args, **kwargs):
                def continuation():
                    invoked.append(True)
                    return function()
                actual_namespace = types.FunctionType(continuation.__code__, function.__globals__, closure=continuation.__closure__)
                return real_dispatch(actual_namespace, *args, **kwargs)
            try:
                from contextlib import nullcontext
                with patch.object(ontology_guards, "dispatch", observed_dispatch), patch.object(ontology_standards, "validate", observed_validate), patch.object(owner, "_candidate", wraps=owner._candidate) if family == "ontology" else nullcontext():
                    with self.assertRaises(Exception) as rejected:
                        invalid()
                    if family == "ontology":
                        self.assertEqual(owner._candidate.call_count, 0)
                self.assertIn("semantic", str(rejected.exception).lower())
                self.assertEqual(invoked, [])
                self.assertEqual([(row["status"], row["complete"]) for row in backend_observations], [("violation", True)])
                self.assertEqual(before, canonical_snapshot(r, target))
                self.observations.append({"family": family, "operation": operation, "case": "invalid", "passed": True, "intended_side_effect": False, "underlying_continuation_invoked": False, "condition": condition, "rules": "unchanged delivered typed contract and SHACL", "backend": "actual-selected-standards", "backend_observations": backend_observations})
            finally:
                restore()
            before = canonical_snapshot(r, target)
            # Duplicate stable action bindings are ambiguous, even though
            # both are individually structurally valid.
            ambiguous = copy.deepcopy(original_contract)
            chosen = next(item for item in ambiguous["actions"] if item["family"] == family and item["operation"] == operation)
            ambiguous["actions"].append(copy.deepcopy(chosen))
            fixture_selection(r, contract=ambiguous)
            with self.assertRaises(Exception): call()
            self.assertEqual(before, canonical_snapshot(r, target))
            self.observations.append({"family": family, "operation": operation, "case": "ambiguous", "passed": True, "intended_side_effect": False})
            fixture_selection(r, contract=original_contract)
            # Removing the independently provisioned environment observes
            # actual unavailable-backend handling, not a mocked response.
            env = r / ".venv-ontology-standards"
            hidden = r / ".guard-backend-unavailable"
            env.rename(hidden)
            try:
                with self.assertRaises(Exception): call()
            finally:
                hidden.rename(env)
            self.assertEqual(before, canonical_snapshot(r, target))
            self.observations.append({"family": family, "operation": operation, "case": "backend-failure", "passed": True, "intended_side_effect": False})
            # A changed installed adapter binding invalidates this action.
            helper_path = r / chosen["dispatch"]["path"]
            old_helper = helper_path.read_bytes()
            helper_path.write_bytes(old_helper + b"\n# Changed after reviewed coverage\n")
            try:
                with self.assertRaises(Exception): call()
            finally:
                helper_path.write_bytes(old_helper)
            self.assertEqual(before, canonical_snapshot(r, target))
            self.observations.append({"family": family, "operation": operation, "case": "stale", "passed": True, "intended_side_effect": False})
            if hasattr(call, "refresh"):
                call.refresh()
            receipt = call()
            after = canonical_snapshot(r, target)
            self.assertTrue(after, (family, receipt))
            result = receipt[0] if isinstance(receipt, tuple) else receipt
            self.assertEqual(result["ontology_guard"]["semantic_status"], "conformant")
            self.assertEqual(result["ontology_guard"]["owning_helper"], "returned")
            cfg = json.loads((r / "ontology-advanced.yaml").read_text())
            adapters = json.loads((r / cfg["profiles"]["guards"]["adapters"]["path"]).read_text())
            self.observations.append({"family": family, "operation": operation, "case": "positive", "passed": True, "reopened": True, "post_state_sha256": digest(after), "backend": "actual-selected-standards", "receipt": result, "adapters_sha256": digest(adapters)})
            authorization_before = canonical_snapshot(r, target)
            with self.assertRaises(Exception) as rejected:
                unauthorized()
            self.assertTrue(str(rejected.exception))
            self.assertTrue(any(word in str(rejected.exception).lower() for word in
                ("confirmation", "confirmed", "authorization", "publisher", "grant", "actor", "scope", "destination", "retirement", "state digest", "owner", "project root", "identity")), str(rejected.exception))
            self.assertEqual(authorization_before, canonical_snapshot(r, target))
            self.observations.append({"family": family, "operation": operation, "case": "unauthorized", "passed": True, "intended_side_effect": False, "boundary": "owning helper confirmation, actor or selected-scope gate", "diagnostic": str(rejected.exception)})
