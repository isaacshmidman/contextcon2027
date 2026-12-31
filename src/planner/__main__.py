from .plans import check_plan, compare, known_receipts, load


def main():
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


if __name__ == "__main__":
    main()
