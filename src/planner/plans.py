"""Check plans and compare them line by line."""

import json
import re
from pathlib import Path

from .calculator import left_to_assign

DATA = Path(__file__).resolve().parents[2] / "data"


def load(name, data=DATA):
    return json.loads((data / name).read_text(encoding="utf-8"))


def known_receipts(data=DATA):
    """Every memory, rule and statement a plan is allowed to point to."""
    memories = {memory["id"] for memory in load("memories.json", data)}
    rules = set(re.findall(r"RULE-\d+", (data / "planning-rules.md").read_text(encoding="utf-8")))
    statements = {f"STATEMENT-{path.stem}" for path in (data / "statements").glob("*.md")}
    return memories | rules | statements


def receipt_texts(facts, data=DATA):
    """What each receipt says, so a report can show more than an ID."""
    texts = {fact.id: f"{fact.who}: {fact.text} (since {fact.since})" for fact in facts}
    rules = (data / "planning-rules.md").read_text(encoding="utf-8")
    texts.update(re.findall(r"\*\*(RULE-\d+):\*\* (.+)", rules))
    for path in (data / "statements").glob("*.md"):
        texts[f"STATEMENT-{path.stem}"] = f"Household statement for {path.stem}"
    return texts


def check_plan(plan, household, receipts):
    """Raise an error if a plan misses money or a line has no real receipt."""
    total = sum(line["amount"] for line in plan.values())
    available = left_to_assign(household)
    if total != available:
        raise ValueError(f"The plan assigns ${total:,}, but ${available:,} is available")
    for name, line in plan.items():
        if not line["receipts"]:
            raise ValueError(f"{name} has no receipt")
        unknown = set(line["receipts"]) - receipts
        if unknown:
            raise ValueError(f"{name} points to unknown receipts: {sorted(unknown)}")


def compare(before, after):
    """One row per plan line, with the new reason and its receipts."""
    if before.keys() != after.keys():
        raise ValueError("Both plans need the same lines")
    return [
        {
            "line": name,
            "before": before[name]["amount"],
            "after": after[name]["amount"],
            "changed": before[name]["amount"] != after[name]["amount"],
            "reason": after[name]["reason"],
            "receipts": after[name]["receipts"],
        }
        for name in before
    ]


def report(title, before, after, texts):
    """The old and new plan side by side, with every receipt written out."""
    rows = compare(before, after)
    out = [f"# {title}", "", "Synthetic data, not financial advice.", ""]
    out += ["| Monthly plan | Before | After | Change |", "| --- | --- | --- | --- |"]
    for row in rows:
        change = row["after"] - row["before"]
        sign = "+" if change > 0 else "-"
        shown = f"{sign}${abs(change):,}" if change else "Same"
        out.append(f"| {_name(row)} | ${row['before']:,} | ${row['after']:,} | {shown} |")
    for row in rows:
        out += ["", f"## {_name(row)}", "", row["reason"], ""]
        out += [f"- **{receipt}:** {texts[receipt]}" for receipt in row["receipts"]]
    return "\n".join(out) + "\n"


def _name(row):
    return row["line"].replace("_", " ").capitalize()
