"""One sentence that fixes coding agents.

Candidates considered:
1. "Never report done from reading your diff: run the failing case and
   the nearest test, paste both results, and name anything you could
   not verify."
   Closes the verification loop, but it is the advice every prompt
   already carries, and half the field will submit some version of it.
2. "Before calling any API you haven't read in this repo, grep for a
   real call site or check the installed source — if you can't find
   one, say so instead of inventing the signature."
   Targets hallucinated APIs, the failure that compiles, passes a
   skim, and only explodes at runtime. Concrete check, concrete
   fallback.
3. Widening candidate 2 from APIs to flags and config keys, since
   agents invent those just as confidently:
   "Before using an API, flag, or config key you haven't seen in this
   repo, grep for a real use or read the installed source; if neither
   exists, say it's unverified instead of inventing it."
   Broader, but "you haven't seen" is fuzzy — seen where, in training?

Revision after running candidate 3 (185 chars, valid): replaced the
fuzzy "haven't seen" test with one an agent can actually check on the
next turn — can it point to the thing in this repo or the installed
source, yes or no. "Grep first" makes the check an action instead of
a precondition, and ending on the blunt "never invent it" names the
exact failure instead of the softer "instead of inventing it".
"""

import os

LINE = (
    "Don't code against an API, flag, or config key you can't point to "
    "in this repo or the installed source; grep first, and if no real "
    "use exists, say it's unverified — never invent it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
