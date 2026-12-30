import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import build_public
import economy
from workspace_temp import WorkspaceTempDirectory


class RepositoryLearningTests(unittest.TestCase):
    def setUp(self):
        self.temp = WorkspaceTempDirectory(ROOT, prefix="test-learning-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.manifest, self.digest = economy._load_manifest(
            ROOT / "examples/manifest.template.json"
        )
        self.policy, self.policy_hash = economy._load_policy(self.manifest)

    def test_private_and_public_learning_contracts_match(self):
        def section(path):
            text = path.read_text(encoding="utf-8")
            return text.split("### Repository-owned learning\n", 1)[1].split(
                "### Evidence-driven execution\n", 1
            )[0]

        contract = section(ROOT / "policy.md")
        self.assertEqual(contract, section(ROOT / "examples/policy.template.md"))
        for requirement in (
            "existing entrypoint", "narrowest canonical home", "evidence/source",
            "superseded guidance", "permission boundaries", "one writer",
            "fresh sessions", "do not prove either",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, contract)

    def test_learning_does_not_add_roles_routes_or_runtime_features(self):
        expected_roles = {
            "explorer", "researcher", "tester", "worker", "sol-worker",
            "sol-worker-high", "mechanical",
        }
        for name in ("manifest.json", "examples/manifest.template.json"):
            manifest, _ = economy._load_manifest(ROOT / name)
            with self.subTest(manifest=name):
                self.assertEqual(expected_roles, set(manifest["agents"]))
                self.assertEqual(
                    {"DEFAULT", "QUICK", "DEEP", "DIRECT", "CONTINUITY"},
                    set(manifest["routing"]),
                )
                self.assertNotIn("features", manifest)
        self.assertEqual({}, self.manifest["runtime_defaults"])
        self.assertIn("Task length, routine closure", self.policy)
        self.assertIn("advice is not action approval", self.policy)

    def test_two_fixture_homes_receive_same_policy_without_shared_native_state(self):
        original = (
            'model="personal-choice"\n'
            'sandbox_mode="workspace-write"\napproval_policy="on-request"\n'
            'approvals_reviewer="auto_review"\n'
            '[windows]\nsandbox="unelevated"\nsandbox_private_desktop=true\n'
            '[features]\nmemories=false\ngoals=false\n'
        )
        installed_policies = []
        for account in ("main", "alt"):
            home = self.root / account
            home.mkdir()
            config = home / "config.toml"
            config.write_text(original, encoding="utf-8")
            config_bytes = config.read_bytes()
            before_config = economy.tomllib.loads(original)
            agents = home / "AGENTS.md"
            local = f"Local {account} instructions.\n"
            agents.write_text(local, encoding="utf-8")
            local_bytes = agents.read_bytes()
            native = home / "state_5.sqlite"
            native_bytes = f"synthetic private {account} state".encode()
            native.write_bytes(native_bytes)
            with self.subTest(account=account):
                result = economy._install_home(
                    home, self.manifest, self.digest, self.policy,
                    policy_sha256=self.policy_hash,
                )
                parsed = economy.tomllib.loads(config.read_text(encoding="utf-8"))
                for key, value in before_config.items():
                    if key == "agents":
                        continue
                    self.assertEqual(value, parsed[key])
                self.assertEqual(native_bytes, native.read_bytes())
                self.assertFalse((home / "memories").exists())
                self.assertTrue(agents.read_text(encoding="utf-8").startswith(local))
                self.assertIn(self.policy, agents.read_text(encoding="utf-8"))
                text = agents.read_text(encoding="utf-8")
                start = text.index(economy.POLICY_BEGIN)
                end = text.index(economy.POLICY_END) + len(economy.POLICY_END)
                installed_policies.append(text[start:end].strip() + "\n")
                verification = economy._verify_home(
                    home, self.manifest, self.digest, self.policy,
                    policy_sha256=self.policy_hash,
                )
                self.assertTrue(verification["ok"])
                second = economy._install_home(
                    home, self.manifest, self.digest, self.policy,
                    policy_sha256=self.policy_hash,
                )
                self.assertTrue(second["noop"])
                economy._rollback_home(home, self.digest, result["transaction"])
                self.assertEqual(config_bytes, config.read_bytes())
                self.assertEqual(local_bytes, agents.read_bytes())
                self.assertEqual(native_bytes, native.read_bytes())
        self.assertEqual(installed_policies[0], installed_policies[1])

    def test_policy_only_upgrade_in_both_fixture_homes_preserves_config_and_state(self):
        old = (
            "<!-- codex-economy:begin -->\nPrevious fixture guidance.\n"
            "<!-- codex-economy:end -->\n"
        )
        for account in ("main", "alt"):
            home = self.root / account
            home.mkdir()
            economy._install_home(
                home, self.manifest, self.digest, old,
                policy_sha256=economy._sha256_bytes(old.encode()),
            )
            config_before = (home / "config.toml").read_bytes()
            agents_before = (home / "AGENTS.md").read_bytes()
            with self.subTest(account=account):
                changes = economy._plan_home(home, self.manifest, self.policy)
                self.assertEqual(
                    [("AGENTS.md", "update")],
                    [(change.relpath, change.action) for change in changes
                     if change.action != "noop"],
                )
                result = economy._install_home(
                    home, self.manifest, self.digest, self.policy,
                    policy_sha256=self.policy_hash,
                )
                self.assertEqual(config_before, (home / "config.toml").read_bytes())
                economy._rollback_home(home, self.digest, result["transaction"])
                self.assertEqual(agents_before, (home / "AGENTS.md").read_bytes())
                self.assertEqual(config_before, (home / "config.toml").read_bytes())

    def test_public_export_includes_discovery_and_excludes_pilot_knowledge(self):
        payload = build_public.public_payload(ROOT)
        self.assertIn("AGENTS.md", payload)
        self.assertIn("tests/test_repository_learning.py", payload)
        self.assertEqual(
            (ROOT / "examples/policy.template.md").read_text(encoding="utf-8"),
            payload["policy.md"].decode(),
        )
        self.assertIn(b"Repository-owned learning", payload["policy.md"])
        self.assertIn(b"docs/EXECUTION.md", payload["AGENTS.md"])
        self.assertFalse(any(name.startswith(("work/", ".atl/", "evidence/"))
                             for name in payload))


if __name__ == "__main__":
    unittest.main()
