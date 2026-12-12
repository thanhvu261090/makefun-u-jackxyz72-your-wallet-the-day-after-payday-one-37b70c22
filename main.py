"""Entry for make.fun bounty: Your Wallet the Day After Payday: One Honest Line.

Writes one honest line (at most 200 characters) to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

ENTRY = (
    "Payday I was rich; today I'm $2.63, a $27 GrabFood receipt for "
    "'one small treat', rent due Friday, and a gym membership I'll use "
    "exactly once — for the free towel."
)


def main() -> None:
    # The bounty caps the line at 200 characters on a single line.
    assert len(ENTRY) <= 200 and "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
