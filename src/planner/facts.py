"""One-line facts saved as Meko memories.

A fact is never edited. When something changes, a new fact names the one it
replaces, so the old one still explains past advice.
"""

import re
from dataclasses import dataclass

PREFIXES = {"decision": "DEC", "goal": "MEM", "preference": "MEM", "constraint": "MEM", "life_event": "MEM"}
FACT_ID = re.compile(r"(?:MEM|DEC)-\d+")


@dataclass(frozen=True)
class Fact:
    id: str
    type: str
    who: str
    text: str
    since: str
    replaces: str = ""
    receipts: tuple = ()
    because: str = ""
    artifact: str = ""

    def line(self):
        parts = [self.id, self.type, self.who, self.text, f"since {self.since}"]
        if self.replaces:
            parts.append(f"replaces {self.replaces}")
        if self.receipts:
            parts.append(f"receipts {', '.join(self.receipts)}")
        if self.because:
            parts.append(f"because {self.because}")
        if self.artifact:
            parts.append(f"artifact {self.artifact}")
        return " | ".join(parts)


def parse(line):
    """Read a saved fact. Returns None for memories Meko wrote on its own."""
    parts = [part.strip() for part in line.split("|")]
    if len(parts) < 5 or not FACT_ID.fullmatch(parts[0]) or parts[1] not in PREFIXES:
        return None
    labels = {}
    for part in parts[4:]:
        label, _, value = part.partition(" ")
        labels[label] = value
    receipts = tuple(item.strip() for item in labels.get("receipts", "").split(",") if item.strip())
    return Fact(*parts[:4], labels.get("since", ""), labels.get("replaces", ""), receipts, labels.get("because", ""), labels.get("artifact", ""))


def parse_all(lines):
    facts = [fact for fact in map(parse, lines) if fact]
    ids = [fact.id for fact in facts]
    repeated = sorted({i for i in ids if ids.count(i) > 1})
    if repeated:
        raise ValueError(f"These fact IDs are used more than once: {repeated}")
    return facts


def active(facts):
    """Facts that no later fact has replaced."""
    replaced = {fact.replaces for fact in facts}
    return [fact for fact in facts if fact.id not in replaced]


def new_fact(facts, type, who, text, since, replaces="", receipts=(), because="", artifact=""):
    if type not in PREFIXES:
        raise ValueError(f"Type must be one of: {', '.join(PREFIXES)}")
    if any("|" in value for value in (who, text, since, because, artifact)):
        raise ValueError("A fact can't contain the | character")
    if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", since):
        raise ValueError("Since must be a month such as 2027-03")
    if type == "decision" and not because.strip():
        raise ValueError("A decision needs a reason")
    if replaces and replaces not in {fact.id for fact in active(facts)}:
        raise ValueError(f"{replaces} is not an active fact")
    prefix = PREFIXES[type]
    numbers = [int(fact.id.split("-")[1]) for fact in facts if fact.id.startswith(prefix)]
    return Fact(f"{prefix}-{max(numbers, default=0) + 1}", type, who, text, since, replaces, tuple(receipts), because, artifact)
