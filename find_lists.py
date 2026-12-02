"""Find SpecStream lists by words, with their row counts and prices. Free, no key.

    python find_lists.py nonprofits --family grants
    python find_lists.py texas construction --family osha-violations
    python find_lists.py louisiana --family environmental-compliance
"""

import argparse

from specstream_lists import SpecStreamError, find_lists

parser = argparse.ArgumentParser(description="Find SpecStream ready lists by words")
parser.add_argument("words", nargs="+")
parser.add_argument("--family", default="", help="one family only: grants, osha-violations, environmental-compliance")
args = parser.parse_args()
try:
    found = find_lists(" ".join(args.words), family=args.family, limit=15)
except SpecStreamError as error:
    raise SystemExit(str(error)) from None
for item in found:
    print(f"{item['rows']:>9,}  ${item['price_usd']:>9,.2f}  {item['page']}")
print("\nRead one with any recipe: --list <path>. Every path is also a page at https://specstream.ai<path>")
