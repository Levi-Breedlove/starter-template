"""Compare compact navigation on the same 48 synthetic records in a named checkout."""

import argparse
from itertools import permutations
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory


def tasks(order, blocked):
    rows = ["# Tasks"]
    checks = ["## Verification matrix"]
    for n in order:
        reason = "Owner decision missing" if n == 4 and blocked else "none"
        rows.append(f"""### T-{n:03} — Show result {n}

- [ ] T-{n:03} complete
- Activity: ready
- Contract / design: REQ-001 / DES-001
- Prerequisites: none
- Acceptance: Show the owned result for T-{n:03}.
- Verification: CHK-{n:03}
- Blocker: {reason}""")
        checks.append(f"| CHK-{n:03} | REQ-001 | T-{n:03} | Read the selected result only. |")
    return "\n\n".join(rows) + "\n\n" + "\n".join(checks) + "\n"


def benchmark(root):
    sys.path.insert(0, str(root.resolve(strict=True)))
    from workflow_engine.context import build_context_packet, render_context_packet
    from workflow_engine.engine import advance, inspect_work, new_work, record_review

    selected = "T-004"
    results = []
    for blocked in (False, True):
        first = visible = size = count = 0
        for order in permutations(range(1, 5)):
            with TemporaryDirectory() as directory:
                repo = Path(directory)
                new_work(repo, "0001-read", "Read a result", route="quick", activate=True)
                spec = repo / "specs/0001-read"
                meta = spec / "work.json"
                state = json.loads(meta.read_bytes())
                state["delivery"] = {"focus": selected}
                meta.write_text(json.dumps(state), encoding="utf-8")
                (spec / "requirements.md").write_text("## REQ-001 — View only owned results\n", encoding="utf-8")
                (spec / "design.md").write_text("## DES-001 — Check ownership\n", encoding="utf-8")
                (spec / "tasks.md").write_text(tasks(order, blocked), encoding="utf-8")
                advance(repo, None, "tasks")
                record_review(repo, None, "tasks", "accepted", "Synthetic fixture only", "Fixture", "delegated")
                advance(repo, None, "implementation")
                report = inspect_work(repo)
                packet = build_context_packet(report)
                ids = [t["id"] for t in packet["tasks"]]
                expected = {f"T-{n:03}" for n in order if n != 4 or not blocked}
                if set(report["eligible_tasks"]) != expected or len(set(ids)) != 3 or not set(ids) <= expected:
                    raise RuntimeError(f"Unexpected readiness or packet for {order}, blocked={blocked}")
                first += ids[0] == selected
                visible += selected in ids
                size += len(render_context_packet(packet))
                count += 1
        results.append(dict(blocked=blocked, cases=count, focus_first=first, focus_visible=visible,
                            mean_packet_characters=round(size / count, 1)))
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    print(json.dumps(benchmark(parser.parse_args().root), indent=2))
