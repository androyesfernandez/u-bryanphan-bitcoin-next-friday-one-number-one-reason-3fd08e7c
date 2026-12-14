"""No spot bid into BoJ Friday.

Thesis in my own words: this is a calendar and positioning call, not a
trend call. Thursday brings the Bank of England and ECB decisions first,
so by Friday the market has already had two chances to price easier
European policy. The Bank of Japan then lands as the last and most
awkward event of the week. If the BoJ lifts its policy rate to 1.50%,
the yen carry trade gets another reason to unwind and global risk
assets lose a quiet source of funding.

Bitcoin is especially exposed here because the spot bid that normally
absorbs dips has already stepped back, shown by roughly $197M of spot
ETF outflows on Friday. Without that steady buyer, a rally built mostly
on short covering has nothing solid underneath it. Shorts squeeze,
price pops, then real spot demand fails to follow through and the move
fades into the Friday close.

That combination points to a lower weekly close around $46,840: not a
crash driven by one headline, but a thin, positioning-led bounce being
hit by tighter Japanese policy after Europe has already moved. The
sequence matters as much as the levels: Europe first, Japan last, and
no spot bid left to catch the fall once covering exhausts itself.
"""

import os

LINE = "Bitcoin closes Fri 18 Dec at $46,840 because BoJ hikes to 1.50% after BoE/ECB Thu, hitting a short-cover rally spot ETFs abandoned (-$197M Fri)."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
