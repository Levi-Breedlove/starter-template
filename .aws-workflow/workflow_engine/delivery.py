"""Read-only views of a single inspected work item. Never change eligibility."""

from __future__ import annotations

import re

STAGES = ("first", "integrated", "engineering", "release")
ACTIVE = ("owner", "implementation", "review", "rework")


def story_fields(block, task, issue, path):
    """Only an Outcome stage line opts a task into the story contract."""
    fields = {}
    for key, value in re.findall(
        r"^[ \t]*-[ \t]+(Outcome stage|Story|Priority|Acceptance|Rejection|Dependency reason):[ \t]*(.*)$",
        block, re.I | re.M,
    ):
        fields.setdefault(key.lower(), []).append(value.strip())

    def field(name):
        values = fields.get(name, [])
        return values[0] if len(values) == 1 else ""

    if field("acceptance"):
        task["acceptance"] = field("acceptance")
    if "outcome stage" not in fields:
        return
    required = ["story", "acceptance", "rejection"]
    if task["dependencies"]:
        required.append("dependency reason")
    missing = [key for key in required if not field(key)]
    priority = field("priority")
    stage = field("outcome stage")
    if not re.fullmatch(r"[1-9][0-9]{0,3}", priority):
        missing.append("priority (1-9999)")
    if stage not in STAGES:
        missing.append("outcome stage (" + ", ".join(STAGES) + ")")
    if missing:
        issue("error", "invalid-story", f"{task['id']} needs one value for " + ", ".join(missing), path)
        return
    task.update(story=field("story"), priority=int(priority), stage=stage,
                rejection=field("rejection"), dependency_reason=field("dependency reason"))


def navigation(report, settings):
    """A preference never adds a task to the engine's eligible set."""
    tasks = {task["id"]: task for task in report["tasks"]}
    notices = []
    if not isinstance(settings, dict):
        notices.append("Invalid delivery settings. Using task defaults.")
        settings = {}
    focus = settings.get("focus")
    if focus is not None:
        if not isinstance(focus, str) or focus not in tasks:
            notices.append("Saved focus missing from this work item. Check the handoff.")
            focus = None
        elif focus not in report["eligible_tasks"]:
            task = tasks[focus]
            reason = task["blocked_reason"] or ("verified" if task["completion_valid"] else "ineligible")
            notices.append(f"{focus} is outside the eligible set ({reason}).")

    def rank(key):
        task = tasks[key]
        return key != focus, not task.get("in_progress"), task.get("priority", 10000)

    ordered = sorted(report["eligible_tasks"], key=rank)
    view = {"suggestions": ordered[:3], "notices": notices}
    if "minutes" in settings:
        view["forecast"] = forecast(tasks, settings["minutes"], notices)
    return view


def forecast(tasks, estimates, notices):
    """Disjoint stage allocations, never a calendar date. Never zero-fill missing work."""
    if not isinstance(estimates, dict):
        notices.append("Invalid minutes map. All remaining estimates are unknown.")
        estimates = {}
    if estimates.keys() - tasks.keys():
        notices.append("Ignored estimates outside this work item.")
    rows = {}
    for key, task in tasks.items():
        if task["completion_valid"]:
            continue
        stage = task.get("stage", "unassigned")
        row = rows.setdefault(stage, {"known_active": 0, "known_wait": 0,
                                      "categories": dict.fromkeys(ACTIVE, 0),
                                      "unpriced": [], "unknown_wait": []})
        values = estimates.get(key, {})
        if not isinstance(values, dict) or values.keys() - {*ACTIVE, "wait"} or any(
                type(value) is not int or value < 0 for value in values.values()):
            notices.append(f"Ignored malformed estimate for {key}.")
            values = {}
        if all(category in values for category in ACTIVE):
            for category in ACTIVE:
                row["categories"][category] += values[category]
                row["known_active"] += values[category]
        else:
            row["unpriced"].append(key)
        if "wait" in values:
            row["known_wait"] += values["wait"]
        else:
            row["unknown_wait"].append(key)
    return {s: rows[s] for s in (*STAGES, "unassigned") if s in rows}


def brief(report):
    """Summarize the next decision and relevant evidence without duplicating the ledger."""
    from .context import _questions, next_action
    from .engine import ROUTES

    tasks = report["tasks"]
    by_id = {task["id"]: task for task in tasks}
    view = report["delivery"]
    count = sum(t["completion_valid"] for t in tasks)
    lines = [f"{report['id']} · {report['phase']} · {count}/{len(tasks)} verified tasks"]
    action = next_action(report)
    if action["kind"] == "eligible-tasks" and view["suggestions"]:
        key, *rest = view["suggestions"]
        task = by_id[key]
        lines.append(f"Next  {key}  {task['title']}")
        for field, label in (("story", "Story"), ("acceptance", "Pass"), ("rejection", "Reject")):
            if task.get(field):
                lines.append(f"{label}  {task[field]}")
        lines.append("Check  " + ", ".join(task["checks"]))
        if rest:
            lines.append("Also eligible  " + ", ".join(rest))
    else:
        lines.append(action["reason"])
        if action["kind"] in ("consult", "resolve-questions"):
            phase = report["phase"]
            if phase == "consultation":
                phase = ROUTES[report["route"]][1]
            opened, questions = _questions(dict(report, phase=phase))
            if report["phase"] == "consultation":
                # Imported questions without a boundary are visible, never implicit holds.
                questions = questions + [q for q in opened if not q.get("blocks")]
            for question in questions[:3]:
                lines.append(f"{question['id']}  {question['prompt']}")
                if question.get("recommendation"):
                    lines.append("Recommendation  " + question["recommendation"])
                lines.append("Why  " + question["why"])
    issues = sorted(report["issues"], key=lambda i: i["severity"] != "error")
    lines.extend(i["message"] for i in issues[:3])
    if len(issues) > 3:
        lines.append(f"See status --json for {len(issues) - 3} more issues.")
    lines.extend(view["notices"])
    held = [t for t in tasks if t["blocked_reason"]]
    lines.extend(f"Held  {t['id']}  {t['blocked_reason']}" for t in held[:2])
    if view.get("forecast"):
        rows = view["forecast"].values()
        missing = sum(len(row["unpriced"]) for row in rows)
        waiting = sum(len(row["unknown_wait"]) for row in rows)
        active = sum(row["known_active"] for row in rows)
        total = len(tasks) - count
        lines.append(f"Remaining estimates in minutes · {total - missing}/{total} tasks priced")
        if missing:
            lines.append(f"Partial active estimate  {active} · total unknown")
        else:
            lines.append(f"Remaining active estimate  {active}")
        if waiting:
            lines.append(f"External wait unknown for {waiting}/{total} tasks")
        lines.append("Incremental effort by stage")
        for stage, row in view["forecast"].items():
            costs = ", ".join(f"{key} {value}" for key, value in row["categories"].items())
            parts = [f"{row['known_active']} known active ({costs})", f"{row['known_wait']} known wait"]
            if row["unpriced"]:
                parts.append(f"unpriced {', '.join(row['unpriced'])}")
            if row["unknown_wait"]:
                parts.append(f"wait unknown for {len(row['unknown_wait'])}")
            lines.append(stage + "  " + " · ".join(parts))
    return "\n".join(lines)
