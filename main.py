"""Hot Take: one controversial but true line about AI coding agents.

Prints the line to stdout and writes it to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, falling back to /output).
Std-lib only, deterministic, no network.
"""

import os

ENTRY = (
    "AI coding agents proved most engineers were paid to type, not to "
    "think \u2014 and now that typing is free, thinking is the only job left."
)


def main():
    # The bounty requires one line of 1 to 199 characters, one sentence.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
