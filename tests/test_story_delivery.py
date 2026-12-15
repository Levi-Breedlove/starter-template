"""Real inspected offline work, with synthetic decisions and timing inputs."""

import itertools
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from workflow_engine.context import build_context_packet, render_context_packet
from workflow_engine.delivery import brief
from workflow_engine.engine import advance, inspect_work, new_work, record_evidence, record_review

IDS = ("T-001", "T-002", "T-003", "T-004")
COST = dict(owner=2, implementation=10, review=3, rework=1, wait=20)


def plan(order=IDS, structured=True):
    markdown, matrix = "# Tasks\n", []
    for key in order:
        number = int(key[-1])
        stage = ("release", "engineering", "integrated", "first")[number-1]
        note = (f"- Story: Customer sees result {number}\n- Priority: {5-number}\n"
                f"- Outcome stage: {stage}\n- Rejection: Deny other owners for {key}.\n") if structured else ""
        markdown += f"""
### {key} — Show result {number}

- [ ] {key} complete
- Activity: ready
- Contract / design: REQ-001 / DES-001
- Prerequisites: none
{note}- Acceptance: Show the owned result for {key}.
- Verification: CHK-{number:03}
- Blocker: none
"""
        matrix.append(f"| CHK-{number:03} | REQ-001 | {key} | Check a read and a denial. |")
    return markdown + "\n## Checks\n\n" + "\n".join(matrix) + "\n"


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        new_work(self.root, "0001-sample", "Read results", route="quick", activate=True)
        self.work = self.root / "specs/0001-sample"
        self.meta = self.work / "work.json"
        self.tasks = self.work / "tasks.md"
        (self.work / "requirements.md").write_text("# Requirements\n\n## REQ-001 — Ownership\n\nOnly owners may view their results.\n")
        (self.work / "design.md").write_text("# Design\n\n## DES-001 — Check identity before reading\n")
        self.settings(focus="T-001")

    def settings(self, **data):
        doc = json.loads(self.meta.read_text())
        doc["delivery"] = data
        self.meta.write_text(json.dumps(doc))

    def start(self, content):
        self.tasks.write_text(content)
        advance(self.root, None, "tasks")
        record_review(self.root, None, "tasks", "accepted", "Synthetic plan for local tests",
                      "Fixture", "delegated")
        return advance(self.root, None, "implementation")

    def test_every_order_respects_focus_and_eligibility(self):
        self.start(plan())
        from workflow_engine.delivery import navigation
        report = inspect_work(self.root)
        for order in itertools.permutations(IDS):
            with self.subTest(order=order):
                for blocked in (True, False):
                    report["eligible_tasks"] = [i for i in order if not (blocked and i == "T-001")]
                    report["delivery"] = navigation(report, {"focus": "T-001"})
                    saved = json.dumps(report)
                    packet = build_context_packet(report)
                    ids = [t["id"] for t in packet["tasks"]]
                    self.assertEqual(ids, ["T-004", "T-003", "T-002"] if blocked else ["T-001", "T-004", "T-003"])
                    self.assertTrue(set(ids) <= set(report["eligible_tasks"]))
                    self.assertEqual(saved, json.dumps(report))

    def test_status_compact_and_reentry_agree(self):
        self.settings(focus="T-004")
        self.start(plan(structured=False))
        files = lambda: {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        before = files()
        cmd = [sys.executable, "-B", str(ROOT / "scripts/workflow.py"), "--root", str(self.root)]
        for _ in range(2):
            status = subprocess.check_output(cmd + ["status", "--brief"], text=True)
            compact = json.loads(subprocess.check_output(cmd + ["context", "--compact"]))
            self.assertIn("Next  T-004", status)
            self.assertIn(compact["tasks"][0]["acceptance"], status)
        self.assertEqual(before, files())

    def test_missing_focus_falls_back_to_in_progress_and_then_priority(self):
        self.settings(focus="T-999")
        r = self.start(plan().replace("Activity: ready", "Activity: in progress", 1))
        self.assertEqual(r["delivery"]["suggestions"], ["T-001", "T-004", "T-003"])
        self.assertIn("missing", brief(r))
        self.assertEqual(r["eligible_tasks"], list(IDS))

    def test_blocked_focus_and_future_decision(self):
        r = self.start(plan().replace("Blocker: none", "Blocker: Waiting on a policy owner.", 1))
        self.assertNotIn("T-001", r["delivery"]["suggestions"])
        self.assertIn("policy owner", brief(r))
        data = json.loads(self.meta.read_text())
        data["questions"] = [dict(id="Q-001", prompt="Which boundary?", why="Affects reads.",
                                  status="open", blocks=["implementation"])]
        self.meta.write_text(json.dumps(data))
        report = inspect_work(self.root)
        self.assertEqual(report["delivery"]["suggestions"], [])
        self.assertIn("Which boundary?", brief(report))

    def test_resume_limits_questions_and_reuses_booking_policy(self):
        doc = json.loads(self.meta.read_text())
        doc["questions"] = [
            dict(id="Q-001", prompt="Can two customers book one time?", why="Collision policy.",
                 status="answered", blocks=["requirements"], answer="No", source="Fixture brief"),
            dict(id="Q-002", prompt="Which test tenant?", why="Live test only.",
                 status="open", blocks=["verification"]),
        ]
        self.meta.write_text(json.dumps(doc))
        self.assertNotIn("Q-", brief(inspect_work(self.root)))
        doc["questions"].extend(
            dict(id=f"Q-00{n}", prompt=f"Booking decision {n}?", why="Affects slot ownership.",
                 recommendation="Preserve the first reservation.", status="open", blocks=["design"])
            for n in range(3, 7))
        self.meta.write_text(json.dumps(doc))
        for report in (inspect_work(self.root), advance(self.root, None, "tasks")):
            answer = brief(report)
            self.assertEqual(answer.count("Booking decision"), 3)
            self.assertIn("Why  Affects slot ownership", answer)
            self.assertIn("Recommendation  Preserve the first reservation", answer)
            for hidden in ("Q-001", "Q-002", "Q-006"):
                self.assertNotIn(hidden, answer)

    def test_bad_preferences_do_not_hide_errors(self):
        self.settings(focus=["T-001"], minutes="unknown")
        r = self.start(plan())
        self.assertIn("Saved focus missing", brief(r))
        self.assertIn("Invalid minutes", brief(r))
        self.assertEqual(r["delivery"]["suggestions"][0], "T-004")
        r["issues"] = [dict(severity="warning", message="low")] * 4 + [
            dict(severity="error", message="high")]
        self.assertLess(brief(r).index("high"), brief(r).index("low"))
        self.assertNotIn("Next  T-", brief(r))

    def test_required_dependency_beats_priority(self):
        self.settings(focus="T-004")
        r = self.start(plan().replace("Prerequisites: none\n- Story: Customer sees result 4",
                                      "Prerequisites: T-003\n- Dependency reason: Need the API.\n- Story: Customer sees result 4"))
        self.assertNotIn("T-004", r["delivery"]["suggestions"])
        self.assertIn("T-003", r["delivery"]["suggestions"])

    def test_invalid_new_story_never_routes(self):
        for broken in (plan().replace("Priority: 4","Priority: 0"), plan().replace("Outcome stage: first","Outcome stage: typo"),
                       plan().replace("- Rejection:", "- Omit:"), plan().replace("Prerequisites: none","Prerequisites: T-001",1),
                       plan().replace("- Acceptance:", "- Acceptance: repeated\n- Acceptance:")):
            self.tasks.write_text(broken)
            r = inspect_work(self.root)
            self.assertIn("invalid-story", {i["code"] for i in r["issues"]})
            self.assertEqual(r["delivery"]["suggestions"], [])

    def test_old_order_without_new_fields(self):
        data = json.loads(self.meta.read_text())
        del data["delivery"]
        self.meta.write_text(json.dumps(data))
        r = self.start(plan(structured=False))
        self.assertEqual(r["delivery"]["suggestions"], list(IDS[:3]))
        self.assertNotIn("forecast", r["delivery"])

    def test_waits_and_unpriced_work_are_never_credited(self):
        self.settings(minutes={"T-001": COST, "T-002": dict(COST, owner=False), "T-003": {"wait": 0}})
        r = self.start(plan())
        rows = r["delivery"]["forecast"]
        self.assertEqual(rows["release"]["known_active"], 16)
        self.assertEqual(rows["release"]["categories"]["owner"], 2)
        self.assertEqual(rows["release"]["known_wait"], 20)
        self.assertEqual(rows["integrated"]["unpriced"], ["T-003"])
        self.assertEqual(rows["integrated"]["unknown_wait"], [])
        self.assertEqual(rows["first"]["unknown_wait"], ["T-004"])
        self.assertIn("1/4 tasks priced", brief(r))
        self.assertIn("Partial active estimate  16 · total unknown", brief(r))
        self.assertIn("malformed", brief(r))
        self.assertIn("owner 2, implementation 10, review 3, rework 1", brief(r))
        for bad in (-1, 2.3, "0", None, [], True):
            self.settings(minutes={"T-002": dict(COST, review=bad)})
            row = inspect_work(self.root)["delivery"]["forecast"]["engineering"]
            self.assertEqual(row["unpriced"], ["T-002"])

    def test_verified_exclusion_and_invalidated_evidence(self):
        self.start(plan())
        self.settings(focus="T-001", minutes=dict.fromkeys(IDS, COST))
        (self.root / "check.md").write_text("Simulated pass for ledger behavior only.")
        (self.root / "input.txt").write_text("sample")
        record_evidence(self.root, None, "CHK-001", "check.md", "pass", "Simulated fixture",
                        "Temporary directory", "Fixture", "2026-12-13T01:00:00+00:00", ["input.txt"])
        self.tasks.write_text(plan().replace("[ ] T-001 complete\n- Activity: ready",
                                             "[x] T-001 complete\n- Activity: complete"))
        r = inspect_work(self.root)
        self.assertTrue(r["tasks"][0]["completion_valid"])
        self.assertNotIn("release", r["delivery"]["forecast"])
        self.assertNotIn("T-001", r["delivery"]["suggestions"])
        (self.root / "input.txt").write_text("different")
        r = inspect_work(self.root)
        self.assertIn("release", r["delivery"]["forecast"])
        self.assertFalse(r["delivery"]["suggestions"])
        self.assertFalse(build_context_packet(r)["tasks"])

    def test_unclassified_questions_visible_without_becoming_new_holds(self):
        doc = json.loads(self.meta.read_text())
        doc["questions"] = [
            dict(id="Q-001", prompt="Which queue?", why="Affects queue selection.",
                 status="open", blocks=[]),
            dict(id="Q-002", prompt="Who owns it?", why="Affects the design.",
                 status="open", blocks=["design"]),
        ]
        self.meta.write_text(json.dumps(doc))
        pending = brief(inspect_work(self.root))
        self.assertIn("Which queue?", pending)
        self.assertLess(pending.index("Who owns it?"), pending.index("Which queue?"))
        self.assertNotIn("Which queue?", brief(advance(self.root, None, "tasks")))

    def test_shared_prerequisites_recheck_on_next_inspection(self):
        content = plan(structured=False)
        for task, deps in (("T-004", "T-002, T-003"), ("T-003", "T-001"), ("T-002", "T-001")):
            left, block = content.split("### " + task, 1)
            content = left + "### " + task + block.replace("Prerequisites: none", "Prerequisites: " + deps, 1)
        self.start(content)
        (self.root / "check.md").write_text("Temporary test receipt.")
        for idx, key in enumerate(IDS, 1):
            src = key + ".txt"
            (self.root / src).write_text("first")
            record_evidence(self.root, None, f"CHK-{idx:03}", "check.md", "pass", "Fixture",
                            "Temporary directory", "Fixture", "2026-12-13T01:00:00+00:00", [src])
            content = content.replace(f"[ ] {key} complete\n- Activity: ready",
                                      f"[x] {key} complete\n- Activity: complete")
            self.tasks.write_text(content)
            report = inspect_work(self.root)
            if idx == 1:
                self.assertEqual(report["eligible_tasks"], ["T-002", "T-003"])
        self.assertTrue(all(t["completion_valid"] for t in report["tasks"]))
        (self.root / "T-001.txt").write_text("revised")
        changed = inspect_work(self.root)
        self.assertTrue(all(not t["completion_valid"] for t in changed["tasks"]))

    def test_large_stories_obey_the_existing_budget(self):
        r = self.start(plan().replace("Customer sees result", "界" * 900))
        for limit in (2000, 6000):
            packet = build_context_packet(r, limit)
            self.assertLessEqual(len(render_context_packet(packet)), limit)
            self.assertEqual(packet["tasks"][0]["id"], "T-001")
