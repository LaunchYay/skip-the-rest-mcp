#!/usr/bin/env python3
"""What an online tool costs a team, answered from team-costs-2026-12.csv alone. No network, no packages.

  python3 cost.py Calendly          every team size in the file
  python3 cost.py Calendly 12       a team of 12
  python3 cost.py --tools           the names in the file
"""
import csv
import os
import sys

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "team-costs-2026-12.csv")
SIGN = {"USD": "$", "EUR": "€"}


def rows():
    with open(FILE, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def says(row):
    """One row as a sentence, with its source."""
    cost = f"{SIGN.get(row['currency'], row['currency'] + ' ')}{row['cost_a_month']} a month"
    text = {
        "sum": cost,
        "at most": f"at most {cost}",
        "free": "free",
        "by use": "nothing for each person, but a price for each thing you do",
        "on request": "the maker gives the price only when asked",
        "not known": "no price found on the maker's pages",
        "not sold": "no plan of this maker holds a team of that size",
    }[row["answer"]]
    people = "1 person" if row["people"] == "1" else f"{row['people']} people"
    plan = f", plan {row['plan']}" if row["plan"] else ""
    source = f"\n    {row['source_page']} (seen {row['source_seen_on']})" if row["source_page"] else ""
    return f"  {people}: {text}{plan}{source}"


def main(words):
    if not words or words[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0
    data = rows()
    names = list(dict.fromkeys(row["tool"] for row in data))
    if words[0] == "--tools":
        print("\n".join(sorted(names, key=str.casefold)))
        return 0
    people = None
    if len(words) > 1 and words[-1].isdigit():
        people = int(words.pop())
        if not 1 <= people <= 50:
            print("The file holds teams of 1 to 50 people.", file=sys.stderr)
            return 2
    wanted = " ".join(words).casefold()
    found = [n for n in names if n.casefold() == wanted] or [n for n in names if wanted in n.casefold()]
    if not found:
        print(f"“{' '.join(words)}” isn't in the file. All names: python3 cost.py --tools", file=sys.stderr)
        return 1
    for name in found:
        lines = [row for row in data if row["tool"] == name]
        print(name)
        if people is not None:
            row = min((r for r in lines if int(r["people"]) >= people), key=lambda r: int(r["people"]))
            if int(row["people"]) != people:
                print(f"  The file has no row for {people}, so this is the next size in it.")
            lines = [row]
        for row in lines:
            print(says(row))
    print("Prices read in December 2026. Those of today: https://skiptherest.com/guides/free-plans")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
