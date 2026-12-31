import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from planner.facts import active, new_fact, parse, parse_all

SAVED = [
    "MEM-1 | goal | Maya and Jordan | Buy a house by 2029 | since 2027-01 | active",
    "DEC-1 | decision | Maya and Jordan | $800 to the house fund | since 2027-01 | active | receipts MEM-1, RULE-2",
    "Maya and Jordan have $2,600 per month available.",
]


class FactsTest(unittest.TestCase):
    def test_reads_saved_facts_and_skips_unlabeled_memories(self):
        facts = parse_all(SAVED)
        self.assertEqual([fact.id for fact in facts], ["MEM-1", "DEC-1"])
        self.assertEqual(facts[1].receipts, ("MEM-1", "RULE-2"))

    def test_new_fact_replaces_the_old_one_without_losing_it(self):
        facts = parse_all(SAVED)
        change = new_fact(facts, "decision", "Maya and Jordan", "Pause the house fund", "2027-03", "DEC-1", ["MEM-1"], "The baby comes first")
        self.assertEqual(change.id, "DEC-2")
        self.assertEqual(parse(change.line()), change)
        self.assertEqual([fact.id for fact in active(facts + [change])], ["MEM-1", "DEC-2"])

    def test_cannot_replace_a_missing_or_replaced_fact(self):
        facts = parse_all(SAVED)
        facts.append(new_fact(facts, "decision", "both", "New plan", "2027-03", "DEC-1", because="Things changed"))
        for old in ("DEC-1", "DEC-9"):
            with self.subTest(old=old), self.assertRaises(ValueError):
                new_fact(facts, "decision", "both", "Another plan", "2027-04", old, because="Things changed")

    def test_rejects_bad_facts(self):
        for change in ({"type": "guess"}, {"text": "a | b"}, {"since": "March"}):
            values = {"type": "goal", "who": "Maya", "text": "Travel", "since": "2027-02", **change}
            with self.subTest(change=change), self.assertRaises(ValueError):
                new_fact([], **values)

    def test_a_decision_needs_a_reason(self):
        with self.assertRaisesRegex(ValueError, "reason"):
            new_fact([], "decision", "Maya", "Travel", "2027-02")

    def test_repeated_ids_are_an_error(self):
        with self.assertRaises(ValueError):
            parse_all([SAVED[0], SAVED[0]])


if __name__ == "__main__":
    unittest.main()
