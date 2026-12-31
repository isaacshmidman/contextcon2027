import argparse
import json
import sys

from .calculator import fund_after, left_to_assign, months_to_pay_off
from .facts import active, new_fact, parse_all
from .plans import check_plan, compare, known_receipts, load, receipt_texts, report


def show_example(_):
    household, plans, receipts = load("household.json"), load("plans.json"), known_receipts()
    for plan in plans.values():
        check_plan(plan, household, receipts)
    print("Synthetic data. Not financial advice.\n")
    for row in compare(plans["january"], plans["march"]):
        mark = "CHANGED" if row["changed"] else "same"
        name = row["line"].replace("_", " ").capitalize()
        print(f"{name}: ${row['before']:,} -> ${row['after']:,} a month ({mark})")
        print(f"  Why: {row['reason']}")
        print(f"  Receipts: {', '.join(row['receipts'])}\n")


def show_left(_):
    print(f"${left_to_assign(load('household.json')):,} left to assign each month")


def show_payoff(args):
    print(f"{months_to_pay_off(args.balance, args.rate, args.payment)} monthly payments")


def show_fund(args):
    print(f"${fund_after(args.start, args.deposits):,.2f}")


def show_facts(_):
    facts = parse_all(sys.stdin)
    current = active(facts)
    for title, group in (("ACTIVE", current), ("REPLACED", [f for f in facts if f not in current])):
        print(title)
        for fact in group:
            print(f"  {fact.line()}")


def show_new_fact(args):
    fact = new_fact(
        parse_all(sys.stdin), args.type, args.who, args.text, args.since, args.replaces, args.receipts,
        args.because, args.artifact,
    )
    print(fact.line())


def check_with_facts(plan, facts):
    receipts = {fact.id for fact in active(facts)}
    receipts |= {r for r in known_receipts() if r.startswith(("RULE-", "STATEMENT-"))}
    check_plan(plan, load("household.json"), receipts)


def show_check(_):
    data = json.load(sys.stdin)
    check_with_facts(data["plan"], parse_all(data["facts"]))
    print("The plan adds up, and every receipt exists")


def show_report(_):
    data = json.load(sys.stdin)
    facts = parse_all(data["facts"])
    check_with_facts(data["after"], facts)
    print(report(data["title"], data["before"], data["after"], receipt_texts(facts)), end="")


def main():
    parser = argparse.ArgumentParser(description="Money math and fact checks for the planner")
    parser.set_defaults(run=show_example)
    commands = parser.add_subparsers()

    def command(name, run, help):
        sub = commands.add_parser(name, help=help)
        sub.set_defaults(run=run)
        return sub

    command("example", show_example, "compare the hand-written January and March plans")
    command("left", show_left, "money left after spending and minimum payments")
    payoff = command("payoff", show_payoff, "payments needed to clear a debt")
    payoff.add_argument("--balance", type=float, required=True)
    payoff.add_argument("--rate", type=float, required=True, help="yearly rate, such as 0.22")
    payoff.add_argument("--payment", type=float, required=True, help="total paid each month")
    fund = command("fund", show_fund, "fund balance after monthly deposits")
    fund.add_argument("--start", type=float, required=True)
    fund.add_argument("--deposits", type=float, nargs="+", required=True)
    command("facts", show_facts, "sort saved facts from stdin into active and replaced")
    fact = command("new-fact", show_new_fact, "write the next fact, given the saved ones on stdin")
    for name in ("type", "who", "text", "since"):
        fact.add_argument(f"--{name}", required=True)
    fact.add_argument("--replaces", default="")
    fact.add_argument("--receipts", nargs="*", default=[])
    fact.add_argument("--because", default="", help="why they chose it, required for decisions")
    fact.add_argument("--artifact", default="", help="content hash of the saved plan")
    command("report", show_report, "compare two plans, given JSON on stdin")
    command("check", show_check, "check a plan and its receipts, given JSON on stdin")

    args = parser.parse_args()
    try:
        args.run(args)
    except ValueError as error:
        sys.exit(f"Error: {error}")


if __name__ == "__main__":
    main()
