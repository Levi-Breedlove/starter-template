"""Offline fixtures for additive adoption, collision boundaries, and recovery."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "bootstrap.py"
SPEC = importlib.util.spec_from_file_location("project_bootstrap", SCRIPT)
bootstrap = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = bootstrap
SPEC.loader.exec_module(bootstrap)


def write(root, relative, content):
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def snapshot(root):
    if not root.exists():
        return None
    return {path.relative_to(root).as_posix(): ("symlink", str(path.readlink())) if path.is_symlink()
            else ("file", path.read_bytes()) if path.is_file() else ("directory",)
            for path in sorted(root.rglob("*"))}


class BootstrapTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name)
        self.source = self.base / "template"
        self.target = self.base / "application"
        self.source.mkdir()
        for relative, content in {
            "workflows/consult.md": "# Consult\nRead [brief](../project/brief.md), [route](brownfield.md), and [template](../templates/project-brief.md).\n",
            "workflows/brownfield.md": "# Brownfield\nPreserve existing ownership.\n",
            "templates/project-brief.md": "# Project brief template\n",
            "templates/work.json": '{"schema_version": 1}\n',
            "workflow_engine/__init__.py": '"""Fixture package; not a runtime integration test."""\n',
            "workflow_engine/engine.py": "# Required fixture implementation module\n",
            "workflow_engine/delivery.py": "# Required delivery projection module\n",
            "workflow_engine/context.py": "# Required fixture context projection module\n",
            "workflow_engine/specifications.py": "# Required fixture specification operations module\n",
            "workflow_engine/runner.py": "# Required fixture execution module\n",
            "workflow_engine/doctor.py": "# Required fixture local setup module\n",
            "workflow_engine/cli.py": "VALUE = 1\n",
            "scripts/workflow.py": "# Fixture wrapper\n",
            "scripts/codex_hooks.py": "# Optional read-only adapter\n",
            "docs/reference/native-hooks.md": "# Hook setup\nSeparate opt-in.\n",
            "guide/06-consultation-interview.md": "# Interview\npython3 scripts/workflow.py --root . context\n",
            "project/brief.md": "DO NOT COPY TEMPLATE PURPOSE\n",
            "delivery/current-handoff.md": "DO NOT COPY TEMPLATE HANDOFF\n",
            "specs/0001-foundation/tasks.md": "DO NOT COPY TEMPLATE BACKLOG\n",
            "evidence/0001-foundation/result.md": "DO NOT COPY TEMPLATE EVIDENCE\n",
            "docs/research/notes.md": "DO NOT COPY RESEARCH\n",
            ".codex/hooks.json": '{"enabled": true}\n',
            ".codex/config.toml": 'trust = "template-only"\n',
            ".codex/workflow.json": '{"active_work": "specs/0001-foundation"}\n',
            ".git/HEAD": "template revision\n",
        }.items():
            write(self.source, relative, content)
        for relative in bootstrap.REQUIRED:
            if not (self.source / relative).exists():
                write(self.source, relative, "# Required guidance fixture\n")

    def plan(self, mode="greenfield", **kwargs):
        return bootstrap.build_plan(self.source, self.target, mode, **kwargs)

    def install(self, mode="greenfield", **kwargs):
        plan = self.plan(mode, **kwargs)
        bootstrap.apply_plan(plan)
        return plan

    def assert_conversation_shortcuts(self):
        instructions = (self.target / "AGENTS.md").read_text(encoding="utf-8")
        for word in ("start", "resume", "status", "feature", "bugfix", "review", "release"):
            self.assertEqual(instructions.count(f"| `{word}` |"), 1)
        self.assertIn("case-insensitive", instructions)
        self.assertIn("not shell commands", instructions)
        self.assertIn("Read-only summary", instructions)
        self.assertIn("the word alone grants none", instructions)
        self.assertIn("do not silently switch or abandon active work", instructions)
        self.assertIn("A shortcut does not grant additional authority", instructions)

    def test_sustainable_lifecycle_is_seeded_without_imposing_a_stack(self):
        source = SCRIPT.parents[1]
        plan = bootstrap.build_plan(source, self.target, "greenfield", visible_records=True)
        files = {item.relative: item.content for item in plan.writes}
        instructions = files["AGENTS.md"].decode()
        self.assertIn("Technology-specific guidance and sustainable development", instructions)
        self.assertIn(".aws-workflow/guide/07-codespaces.md", instructions)
        self.assertIn("do not add Docker or emulators", instructions)
        self.assertIn("temporary tests", files[".aws-workflow/guide/07-codespaces.md"].decode())
        self.assertIn("upstream", files["project/tech.md"].decode())
        self.assertIn("peak build/test usage", files["delivery/environment-capabilities.md"].decode())
        self.assertNotIn("Dockerfile", files)
        self.assertNotIn("compose.yaml", files)
        manifest = json.loads(files[".aws-workflow/manifest.json"])
        for relative in (".aws-workflow/guide/07-codespaces.md", ".aws-workflow/scripts/bootstrap.py"):
            self.assertEqual(manifest["managed_files"][relative], bootstrap.digest(files[relative]))
        self.assertFalse(self.target.exists())
        write(self.target, "project/tech.md", "# Existing company technology standards\n")
        brownfield = bootstrap.build_plan(source, self.target, "brownfield", tech="project/tech.md")
        self.assertNotIn("project/tech.md", {item.relative for item in brownfield.writes})
        self.assertIn("project/tech.md", brownfield.preserved)
        self.assertEqual((self.target / "project/tech.md").read_text(encoding="utf-8"),
                         "# Existing company technology standards\n")

    def test_storage_policy_reaches_both_adoption_modes(self):
        source = SCRIPT.parents[1]
        policy = (source / "AGENTS.md").read_text(encoding="utf-8").split(
            "Use native tooling across the repository.", 1)[1].split("At onboarding", 1)[0]
        self.assertIn("default Docker Engine builder", policy)
        self.assertIn("success and failure", policy)
        for mode in ("greenfield", "brownfield"):
            with self.subTest(mode=mode):
                target = self.base / mode
                target.mkdir()
                prior = b"# Project rules\nPreserve this workflow.\n"
                if mode == "brownfield":
                    (target / "AGENTS.md").write_bytes(prior)
                before = snapshot(target)
                plan = bootstrap.build_plan(source, target, mode, visible_records=(mode == "greenfield"))
                self.assertEqual(before, snapshot(target))
                files = {item.relative: item.content for item in plan.writes}
                self.assertIn(policy, files["AGENTS.md"].decode())
                if mode == "brownfield":
                    self.assertTrue(files["AGENTS.md"].startswith(prior))
                guide = files[".aws-workflow/guide/07-codespaces.md"].decode()
                for term in ("backing mount", "BUILDX_BUILDER", "TemporaryDirectory",
                             "docker compose run --rm", "recovery margin", "controlled failure"):
                    self.assertIn(term, guide)
                record = files[plan.paths["environment_capabilities"]].decode()
                self.assertIn("memory limit", record)
                self.assertIn("post-run usage", record)
                self.assertFalse(any(Path(p).name in {"Dockerfile", "compose.yaml", "daemon.json"}
                                     or p.startswith(".github/workflows/") for p in files))

    def test_greenfield_preview_has_no_effect_and_apply_starts_fresh(self):
        before_source = snapshot(self.source)
        plan = self.plan()
        self.assertFalse(self.target.exists())
        self.assertEqual(snapshot(self.source), before_source)
        self.assertEqual(plan.summary()["status"], "preview")
        bootstrap.apply_plan(plan)
        self.assertTrue((self.target / ".aws-workflow/workflow_engine/cli.py").is_file())
        self.assertFalse((self.target / "specs").exists())
        self.assertFalse((self.target / ".codex").exists())
        self.assertTrue((self.target / ".aws-workflow/workflow_engine/native_preflight.py").is_file())
        self.assertIn("On the first user-initiated application consultation, greet warmly", (self.target / "AGENTS.md").read_text())
        self.assertIn("resume it rather than restarting the welcome", (self.target / "AGENTS.md").read_text())
        self.assert_conversation_shortcuts()
        self.assertIn("/.workflow-state/", (self.target / ".gitignore").read_text())
        contents = "\n".join(path.read_text() for path in self.target.rglob("*") if path.is_file())
        self.assertNotIn("DO NOT COPY", contents)
        manifest = json.loads((self.target / bootstrap.MANIFEST).read_text())
        self.assertEqual(manifest["schema_version"], 2)
        self.assertEqual({key: manifest["paths"][key] for key in bootstrap.FOUNDATIONS},
                         bootstrap.FOUNDATIONS)
        instructions = (self.target / "AGENTS.md").read_text()
        for path in bootstrap.FOUNDATIONS.values():
            self.assertTrue((self.target / path).is_file())
            self.assertIn(path, manifest["editable_project_records"])
            self.assertIn(f"]({path})", instructions)
        self.assertEqual(manifest["identity"], "codex-aws-workflow")
        self.assertIn("Consultation has not started", (self.target / manifest["paths"]["brief"]).read_text())
        self.assertEqual(snapshot(self.source), before_source)

    def test_existing_git_directory_survives_greenfield(self):
        write(self.target, ".git/HEAD", "ref: refs/heads/main\n")
        self.install()
        self.assertEqual((self.target / ".git/HEAD").read_text(), "ref: refs/heads/main\n")

    def test_brownfield_preserves_instructions_code_state_and_configuration(self):
        originals = {
            "AGENTS.md": "# Existing instructions\r\nUse the established architecture.\r\n",
            "README.md": "Existing project\n", "src/main.py": "local_dirty_change = 1\n",
            "infrastructure/state.tfstate": '{"serial": 72}\n',
            ".github/workflows/release.yml": "name: Existing release\n",
            ".codex/config.toml": "existing = true\n", ".codex/hooks.json": '{"existing": true}\n',
            ".codex/workflow.json": '{"active_work": "specs/existing"}\n',
            "project/brief.md": "Existing canonical requirements and architecture\n",
            "delivery/current-handoff.md": "Existing continuation point\n",
        }
        for path, content in originals.items():
            write(self.target, path, content)
        saved = {path: (self.target / path).read_bytes() for path in originals}
        plan = self.install("brownfield")
        for path, content in saved.items():
            actual = (self.target / path).read_bytes()
            self.assertTrue(actual.startswith(content) if path == "AGENTS.md" else actual == content, path)
        self.assert_conversation_shortcuts()
        self.assertEqual(plan.paths["brief"], "project/brief.md")
        self.assertFalse((self.target / ".aws-workflow/project/brief.md").exists())
        linked = (self.target / ".aws-workflow/workflows/consult.md").read_text()
        self.assertIn("../../project/brief.md", linked)

    def test_nested_git_metadata_cannot_be_mapped_or_used_as_installation_root(self):
        relative = "vendor/nested/.GIT/description"
        write(self.target, relative, "Nested checkout metadata\n")
        before = snapshot(self.target)
        for options in ({"tech": relative}, {"authorities": [relative]}):
            with self.subTest(options=options), self.assertRaisesRegex(bootstrap.BootstrapError, "Reserved"):
                self.plan("brownfield", **options)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "Git metadata"):
            bootstrap.build_plan(self.source, (self.target / relative).parent / "app", "greenfield")
        self.assertEqual(snapshot(self.target), before)

    def test_custom_authority_paths_are_mapped_without_migration(self):
        write(self.target, "architecture/product.md", "Existing product authority\n")
        write(self.target, "operations/resume.md", "Existing handoff\n")
        write(self.target, "backlog/README.md", "Existing canonical tasks\n")
        plan = self.install("brownfield", brief="architecture/product.md", handoff="operations/resume.md", authorities=["backlog"])
        self.assertEqual(plan.paths["brief"], "architecture/product.md")
        self.assertIn("`backlog`", (self.target / "AGENTS.md").read_text())
        self.assertEqual(self.plan("brownfield").writes, [])
        self.assertFalse((self.target / "specs").exists())

    def test_rerun_is_idempotent_and_preserves_project_edits(self):
        plan = self.install()
        write(self.target, plan.paths["brief"], "Now contains accepted application decisions.\n")
        with (self.target / "AGENTS.md").open("a") as stream:
            stream.write("\nAdditional project instruction.\n")
        before = snapshot(self.target)
        repeated = self.plan()
        self.assertEqual(repeated.writes, [])
        bootstrap.apply_plan(repeated)
        self.assertEqual(snapshot(self.target), before)
        self.assertEqual(repeated.summary()["status"], "unchanged")

    def test_changed_managed_file_blocks_without_side_effects(self):
        self.install()
        write(self.target, ".aws-workflow/workflows/consult.md", "Local customization\n")
        before = snapshot(self.target)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "Content collisions"):
            self.plan()
        self.assertEqual(snapshot(self.target), before)

    def test_missing_managed_file_is_not_silently_recreated(self):
        self.install()
        (self.target / ".aws-workflow/workflows/consult.md").unlink()
        before = snapshot(self.target)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "installed file missing"):
            self.plan()
        self.assertEqual(snapshot(self.target), before)

    def test_source_updates_require_explicit_review(self):
        self.install()
        write(self.source, "workflows/consult.md", "Updated workflow\n")
        before = snapshot(self.target)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "explicit update/merge"):
            self.plan()
        self.assertEqual(snapshot(self.target), before)

    def test_clean_distribution_selects_visible_project_records_once(self):
        plan = self.install(visible_records=True)
        for key, path in bootstrap.LOGICAL.items():
            self.assertEqual(plan.paths[key], path)
            self.assertTrue((self.target / path).is_file())
        self.assertEqual(self.plan().writes, [])
        package = self.target / bootstrap.NAMESPACE
        self.assertEqual(bootstrap.build_plan(package, self.target, "greenfield").writes, [])

    def test_mapped_brownfield_foundations_stay_canonical(self):
        mapping = {key: f"engineering/{key}.md" for key in bootstrap.FOUNDATIONS}
        for key, path in mapping.items():
            write(self.target, path, f"Existing {key} with a local unsaved decision.\n")
        receipt = self.install("brownfield", **mapping)
        for key, path in mapping.items():
            self.assertEqual(receipt.paths[key], path)
            self.assertEqual((self.target / path).read_text(), f"Existing {key} with a local unsaved decision.\n")
            self.assertFalse((self.target / bootstrap.FOUNDATIONS[key]).exists())
        self.assertEqual(self.plan("brownfield").writes, [])

    def test_legacy_upgrade_keeps_project_records_and_user_instruction_bytes(self):
        # Reproduce the v1 layout using its actual mapped brief, managed block
        # digest and inventory. The new release adds four unmapped foundations.
        self.install()
        manifest_file = self.target / bootstrap.MANIFEST
        manifest = json.loads(manifest_file.read_text())
        old_brief = ".aws-workflow/project/brief.md"
        old_path = self.target / old_brief
        old_path.parent.mkdir(parents=True, exist_ok=True)
        (self.target / manifest["paths"]["brief"]).rename(old_path)
        old_path.write_text("A saved, canonical decision from before the upgrade.\n")
        manifest["paths"]["brief"] = old_brief
        for key in ("requirements", "tech", "structure", "architecture"):
            (self.target / manifest["paths"].pop(key)).unlink()
        manifest["editable_project_records"] = sorted(manifest["paths"][k] for k in bootstrap.LOGICAL if k in manifest["paths"])
        manifest["schema_version"] = 1
        old_block = bootstrap.BEGIN + "\nPrevious package instructions\n" + bootstrap.END
        manifest["agent_block_sha256"] = bootstrap.digest(old_block.encode())
        before_instructions = b"# Established project instructions\r\n"
        after_instructions = b"\n# Additional local note\n"
        (self.target / "AGENTS.md").write_bytes(before_instructions + old_block.encode() + after_instructions)
        manifest_file.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
        write(self.target, "docs/design.md", "Reviewed architecture.\n")
        write(self.source, "workflows/consult.md", "Revised consultation.\n")
        before = snapshot(self.target)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "explicit update/merge"):
            self.plan()
        plan = self.plan(architecture="docs/design.md", upgrade=True)
        self.assertEqual(snapshot(self.target), before)
        bootstrap.apply_plan(plan)
        manifest = json.loads(manifest_file.read_text())
        self.assertEqual(manifest["schema_version"], 2)
        self.assertEqual(manifest["paths"]["brief"], old_brief)
        self.assertEqual(manifest["paths"]["architecture"], "docs/design.md")
        self.assertFalse((self.target / "project/brief.md").exists())
        self.assertEqual(old_path.read_text(), "A saved, canonical decision from before the upgrade.\n")
        self.assertEqual((self.target / "docs/design.md").read_text(), "Reviewed architecture.\n")
        instructions = (self.target / "AGENTS.md").read_bytes()
        self.assertTrue(instructions.startswith(before_instructions))
        self.assertTrue(instructions.endswith(after_instructions))
        self.assertEqual(self.plan().writes, [])

    def test_upgrade_stops_on_modified_managed_file_or_unowned_new_file(self):
        self.install()
        managed = ".aws-workflow/workflows/consult.md"
        original = (self.target / managed).read_bytes()
        write(self.source, "workflows/consult.md", "New package guidance.\n")
        write(self.target, managed, "Local consultant guidance.\n")
        before = snapshot(self.target)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "Content collisions"):
            self.plan(upgrade=True)
        self.assertEqual(snapshot(self.target), before)
        (self.target / managed).write_bytes(original)
        write(self.source, "workflows/new-guide.md", "Newer file.\n")
        write(self.target, ".aws-workflow/workflows/new-guide.md", "Unowned file.\n")
        with self.assertRaisesRegex(bootstrap.BootstrapError, "workflows/new-guide"):
            self.plan(upgrade=True)

    def test_installed_package_reuses_original_digest_and_remaps_links(self):
        write(self.source, "guide/internal.md", "[Project tech](../project/tech.md)\n[Requirements](../project/requirements.md)\n")
        self.install()
        package = self.target / bootstrap.NAMESPACE
        first_manifest = json.loads((self.target / bootstrap.MANIFEST).read_text())
        self.assertEqual(bootstrap.build_plan(package, self.target, "greenfield").writes, [])
        other = self.base / "existing-project"
        write(other, "docs/our-stack.md", "Already approved.\n")
        plan = bootstrap.build_plan(package, other, "brownfield", tech="docs/our-stack.md")
        bootstrap.apply_plan(plan)
        manifest = json.loads((other / bootstrap.MANIFEST).read_text())
        self.assertEqual(manifest["source_digest"], first_manifest["source_digest"])
        self.assertIn("../../docs/our-stack.md", (other / ".aws-workflow/guide/internal.md").read_text())
        cli = (other / ".aws-workflow/guide/06-consultation-interview.md").read_text()
        self.assertIn("python3 .aws-workflow/scripts/workflow.py", cli)
        self.assertNotIn(".aws-workflow/.aws-workflow", cli)
        self.assertEqual(bootstrap.build_plan(package, other, "brownfield").writes, [])
        self.assertEqual(bootstrap.build_plan(self.source, other, "brownfield").writes, [])
        write(package, "workflows/consult.md", "Local changes must stay private.\n")
        with self.assertRaisesRegex(bootstrap.BootstrapError, "differ from their manifest"):
            bootstrap.build_plan(package, self.base / "unused", "greenfield")

    def test_missing_required_runtime_module_blocks_before_writes(self):
        for name in ("engine.py", "delivery.py", "context.py", "specifications.py", "runner.py", "doctor.py"):
            with self.subTest(module=name):
                path = self.source / "workflow_engine" / name
                original = path.read_bytes()
                path.unlink()
                with self.assertRaisesRegex(bootstrap.BootstrapError, "workflow_engine/" + name):
                    self.plan()
                self.assertFalse(self.target.exists())
                path.write_bytes(original)

    def test_partial_renderer_never_produces_a_package(self):
        for name in ("scripts/architecture.py", "scripts/architecture.mjs", "docs/reference/architecture-diagrams.md"):
            with self.subTest(asset=name):
                path = self.source / name
                original = path.read_bytes()
                path.unlink()
                with self.assertRaisesRegex(bootstrap.BootstrapError, name):
                    self.plan()
                self.assertFalse(self.target.exists())
                path.write_bytes(original)

    def test_missing_required_consultation_guidance_blocks_before_writes(self):
        (self.source / "workflows/feature.md").unlink()
        before = snapshot(self.target)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "workflows/feature.md"):
            self.plan()
        self.assertEqual(snapshot(self.target), before)

    def test_runtime_ignore_appends_preserving_bytes_and_project_edits(self):
        original = b"# Existing project ignores\r\nnode_modules/\r\n.env"
        self.target.mkdir()
        (self.target / ".gitignore").write_bytes(original)
        self.install("brownfield")
        actual = (self.target / ".gitignore").read_bytes()
        self.assertTrue(actual.startswith(original))
        self.assertEqual(actual.count(bootstrap.IGNORE_BEGIN.encode()), 1)
        with (self.target / ".gitignore").open("ab") as stream:
            stream.write(b"\n# User addition\nartifacts/\n")
        before = snapshot(self.target)
        self.assertEqual(self.plan("brownfield").writes, [])
        self.assertEqual(snapshot(self.target), before)

    def test_modified_runtime_ignore_requires_merge_without_writes(self):
        self.install()
        path = self.target / ".gitignore"
        path.write_text(path.read_text().replace("/.workflow-state/", "!/runtime/"))
        before = snapshot(self.target)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "runtime ignore block changed"):
            self.plan()
        self.assertEqual(snapshot(self.target), before)

    def test_unowned_runtime_ignore_markers_block_adoption(self):
        write(self.target, ".gitignore", bootstrap.IGNORE_BLOCK + "\n")
        before = snapshot(self.target)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "ignore markers are ambiguous"):
            self.plan("brownfield")
        self.assertEqual(snapshot(self.target), before)

    def test_runtime_ignore_concurrent_edit_is_preserved(self):
        write(self.target, ".gitignore", ".env\n")
        plan = self.plan("brownfield")
        write(self.target, ".gitignore", ".env\n# Concurrent change\n")
        before = snapshot(self.target)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "changed since preview"):
            bootstrap.apply_plan(plan)
        self.assertEqual(snapshot(self.target), before)

    def test_source_inventory_error_cannot_silently_omit_guidance(self):
        actual_walk = bootstrap.os.walk

        def denied_walk(directory, *, followlinks=False, onerror=None):
            if Path(directory) == self.source / "guide":
                error = PermissionError("fixture: selected guidance cannot be listed")
                if onerror is not None:
                    onerror(error)
                return iter(())
            return actual_walk(directory, followlinks=followlinks, onerror=onerror)

        before = snapshot(self.source)
        with mock.patch.object(bootstrap.os, "walk", side_effect=denied_walk):
            with self.assertRaisesRegex(bootstrap.BootstrapError, "completely inventory"):
                self.plan()
        self.assertEqual(snapshot(self.source), before)
        self.assertFalse(self.target.exists())

    def test_instruction_marker_conflict_blocks_before_any_writes(self):
        write(self.target, "AGENTS.md", "User content\n" + bootstrap.BEGIN + "\ncustom block\n" + bootstrap.END)
        before = snapshot(self.target)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "manual merge required"):
            self.plan("brownfield")
        self.assertEqual(snapshot(self.target), before)

    def test_existing_namespace_is_not_claimed_or_overwritten(self):
        write(self.target, ".aws-workflow/local.md", "User-owned namespace\n")
        before = snapshot(self.target)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "already exists"):
            self.plan("brownfield")
        self.assertEqual(snapshot(self.target), before)

    def test_greenfield_does_not_adopt_a_populated_application(self):
        write(self.target, "README.md", "Existing project\n")
        before = snapshot(self.target)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "not empty"):
            self.plan()
        self.assertEqual(snapshot(self.target), before)

    def test_traversal_and_overlapping_roots_are_rejected(self):
        for source, target in ((self.source, self.source), (self.source, self.source / "child"),
                               (self.source, self.base), (self.source, self.base / "unused/../escape")):
            with self.subTest(source=source, target=target):
                with self.assertRaises(bootstrap.BootstrapError):
                    bootstrap.build_plan(source, target, "greenfield")
        self.target.mkdir()
        for kwargs in ({"brief": "../outside.md"}, {"handoff": "/tmp/outside.md"}, {"authorities": [".git/HEAD"]}):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(bootstrap.BootstrapError):
                    self.plan("brownfield", **kwargs)
        self.assertEqual(snapshot(self.target), {})

    def test_symlink_target_or_source_asset_is_rejected(self):
        outside = self.base / "outside"
        outside.mkdir()
        self.target.symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "Symlink"):
            self.plan("brownfield")
        self.target.unlink()
        self.target.mkdir()
        (self.target / "AGENTS.md").symlink_to(self.source / "project/brief.md")
        with self.assertRaisesRegex(bootstrap.BootstrapError, "Symlink"):
            self.plan("brownfield")
        (self.target / "AGENTS.md").unlink()
        (self.source / "templates/external.md").symlink_to(self.source / "project/brief.md")
        with self.assertRaisesRegex(bootstrap.BootstrapError, "Symlink"):
            self.plan("brownfield")
        self.assertEqual(snapshot(outside), {})

    def test_dangling_symlink_output_parent_is_rejected(self):
        self.target.mkdir()
        (self.target / "project").symlink_to(self.base / "missing", target_is_directory=True)
        before = snapshot(self.target)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "Symlink"):
            self.plan("brownfield")
        self.assertEqual(snapshot(self.target), before)

    def test_existing_target_changes_between_preview_and_apply_are_preserved(self):
        write(self.target, "AGENTS.md", "Original\n")
        plan = self.plan("brownfield")
        write(self.target, "AGENTS.md", "Concurrent user change\n")
        before = snapshot(self.target)
        with self.assertRaisesRegex(bootstrap.BootstrapError, "changed since preview"):
            bootstrap.apply_plan(plan)
        self.assertEqual(snapshot(self.target), before)

    def test_write_failure_rolls_back_additions_and_restores_instructions(self):
        write(self.target, "AGENTS.md", "Exact original content\n")
        write(self.target, ".gitignore", ".env\n# Existing ignore bytes\n")
        write(self.target, "src/main.py", "Preserved dirty code\n")
        before = snapshot(self.target)
        plan = self.plan("brownfield")
        actual_link = bootstrap.os.link

        def fail_manifest(source, destination, **kwargs):
            if Path(destination).name == "manifest.json":
                raise OSError("simulated final write failure")
            return actual_link(source, destination, **kwargs)

        with mock.patch.object(bootstrap.os, "link", side_effect=fail_manifest):
            with self.assertRaisesRegex(bootstrap.BootstrapError, "rolled back"):
                bootstrap.apply_plan(plan)
        self.assertEqual(snapshot(self.target), before)

    def test_link_rewrite_preserves_local_targets_and_records_excluded_references(self):
        write(self.source, "guide/sample.md", "[Application](../project/brief.md)\n[Framework backlog](../specs/0001-foundation/tasks.md)\n[Public](https://docs.aws.amazon.com/)\n")
        plan = self.install()
        copied = (self.target / ".aws-workflow/guide/sample.md").read_text()
        self.assertIn("[Application](../../project/brief.md)", copied)
        self.assertIn("Framework backlog (template reference omitted)", copied)
        self.assertIn("[Public](https://docs.aws.amazon.com/)", copied)
        self.assertEqual(plan.omitted_references, ["guide/sample.md: ../specs/0001-foundation/tasks.md"])
        commands = (self.target / ".aws-workflow/guide/06-consultation-interview.md").read_text()
        self.assertIn("python3 .aws-workflow/scripts/workflow.py", commands)

    def test_cli_is_dry_run_by_default_and_json_errors_are_bounded(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "--source", str(self.source), "--target", str(self.target), "--mode", "greenfield", "--json"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["status"], "preview")
        self.assertFalse(self.target.exists())
        failure = subprocess.run([sys.executable, str(SCRIPT), "--source", str(self.source), "--target", str(self.target), "--mode", "brownfield", "--json"], capture_output=True, text=True)
        self.assertEqual(failure.returncode, 1)
        self.assertEqual(json.loads(failure.stdout)["status"], "blocked")
        self.assertFalse(self.target.exists())


if __name__ == "__main__":
    unittest.main()
