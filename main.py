"""The Office One-Liner Open - Akun 2 v3 reviser.

Writes one short office joke to entry.txt in the output directory
chosen by MAKEFUN_OUTPUT_DIR, or /output when unset.

The joke: the "quick sync" that never ends. The boss promises
15 minutes, the meeting runs 47, it closes by scheduling another
meeting, and the narrator has been trapped in the loop since
March 2023. Staccato sentences, hyper-specific numbers, quoted
dialogue, and the reversal lands in the final clause.
"""

import os

ENTRY = (
    "Boss: 'Quick 15-minute sync.' "
    "47 minutes later: 'Let's circle back Thursday.' "
    "I've been circling back since March 2023."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
